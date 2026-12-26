from datetime import datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.evidence import (
    DocumentStatus,
    ReviewDecision,
)

from app.models.document import Document
from app.models.evidence_audit_log import EvidenceAuditLog


class DocumentNotFoundError(Exception):
    pass


class InvalidDocumentTransitionError(Exception):
    pass


class EvidenceGovernanceService:

    def get_document(
        self,
        db: Session,
        document_id: int,
    ) -> Document:

        document = db.get(
            Document,
            document_id,
        )

        if document is None:
            raise DocumentNotFoundError(
                "Document not found."
            )

        return document

    def list_pending_documents(
        self,
        db: Session,
    ) -> list[Document]:

        statement = (
            select(Document)
            .where(
                Document.review_status
                == DocumentStatus.PENDING_REVIEW.value
            )
            .order_by(Document.created_at.asc())
        )

        return list(
            db.scalars(statement).all()
        )

    def review_document(
        self,
        db: Session,
        document_id: int,
        reviewer_id: int,
        decision: ReviewDecision,
        notes: str | None = None,
    ) -> Document:

        document = self.get_document(
            db,
            document_id,
        )

        if document.review_status not in {
            DocumentStatus.PENDING_REVIEW.value,
            DocumentStatus.REJECTED.value,
        }:
            raise InvalidDocumentTransitionError(
                "This document cannot be reviewed in its current state."
            )

        previous_status = document.review_status

        if decision == ReviewDecision.APPROVE:

            if document.status != "processed":
                raise InvalidDocumentTransitionError(
                    "Document ingestion must complete before approval."
                )

            document.review_status = (
                DocumentStatus.APPROVED.value
            )

            document.is_active = True

        elif decision == ReviewDecision.REJECT:

            document.review_status = (
                DocumentStatus.REJECTED.value
            )

            document.is_active = False

        elif decision == ReviewDecision.REQUEST_REVISION:

            document.review_status = (
                DocumentStatus.PENDING_REVIEW.value
            )

            document.is_active = False

        else:

            raise InvalidDocumentTransitionError(
                "Unsupported review decision."
            )

        document.reviewed_by = reviewer_id
        document.reviewed_at = datetime.utcnow()
        document.review_notes = notes

        audit = EvidenceAuditLog(
            document_id=document.id,
            actor_id=reviewer_id,
            action=decision.value,
            previous_status=previous_status,
            new_status=document.review_status,
            notes=notes,
        )

        db.add(audit)

        try:

            db.commit()
            db.refresh(document)

            return document

        except Exception:

            db.rollback()
            raise

    def revoke_document(
        self,
        db: Session,
        document_id: int,
        actor_id: int,
        reason: str,
    ) -> Document:

        document = self.get_document(
            db,
            document_id,
        )

        if document.review_status not in {
            DocumentStatus.APPROVED.value,
            DocumentStatus.SUPERSEDED.value,
        }:
            raise InvalidDocumentTransitionError(
                "Only approved or superseded documents can be revoked."
            )

        previous_status = document.review_status

        document.review_status = (
            DocumentStatus.REVOKED.value
        )

        document.is_active = False

        document.reviewed_by = actor_id
        document.reviewed_at = datetime.utcnow()
        document.review_notes = reason

        db.add(
            EvidenceAuditLog(
                document_id=document.id,
                actor_id=actor_id,
                action="revoke",
                previous_status=previous_status,
                new_status=document.review_status,
                notes=reason,
            )
        )

        try:

            db.commit()
            db.refresh(document)

            return document

        except Exception:

            db.rollback()
            raise

    def list_audit_history(
        self,
        db: Session,
        document_id: int,
    ) -> list[EvidenceAuditLog]:

        self.get_document(
            db,
            document_id,
        )

        statement = (
            select(EvidenceAuditLog)
            .where(
                EvidenceAuditLog.document_id == document_id
            )
            .order_by(
                EvidenceAuditLog.created_at.asc()
            )
        )

        return list(
            db.scalars(statement).all()
        )

    def supersede_document(
        self,
        db: Session,
        old_document_id: int,
        new_document_id: int,
        actor_id: int,
        notes: str,
    ) -> Document:

        old_document = self.get_document(
            db,
            old_document_id,
        )

        new_document = self.get_document(
            db,
            new_document_id,
        )

        if old_document.review_status != DocumentStatus.APPROVED.value:
            raise InvalidDocumentTransitionError(
                "Only approved documents can be superseded."
            )

        if new_document.review_status != DocumentStatus.APPROVED.value:
            raise InvalidDocumentTransitionError(
                "The replacement must be approved first."
            )

        if old_document.id == new_document.id:
            raise InvalidDocumentTransitionError(
                "A document cannot supersede itself."
            )

        if new_document.supersedes_document_id is not None:
            raise InvalidDocumentTransitionError(
                "The replacement document is already linked to another version."
            )

        previous_status = old_document.review_status

        old_document.review_status = DocumentStatus.SUPERSEDED.value
        old_document.is_active = False

        new_document.supersedes_document_id = old_document.id
        new_document.is_active = True

        db.add_all([
            EvidenceAuditLog(
                document_id=old_document.id,
                actor_id=actor_id,
                action="superseded",
                previous_status=previous_status,
                new_status=old_document.review_status,
                notes=notes,
            ),
            EvidenceAuditLog(
                document_id=new_document.id,
                actor_id=actor_id,
                action="version_linked",
                previous_status=DocumentStatus.APPROVED.value,
                new_status=DocumentStatus.APPROVED.value,
                notes=f"Supersedes document {old_document.id}: {notes}",
            ),
        ])

        try:
            db.commit()
            db.refresh(old_document)
            db.refresh(new_document)

            return new_document

        except Exception:
            db.rollback()
            raise