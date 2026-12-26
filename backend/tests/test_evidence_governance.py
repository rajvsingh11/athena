import pytest

from app.core.evidence import (
    DocumentStatus,
    ReviewDecision,
)

from app.services.evidence_governance_service import (
    EvidenceGovernanceService,
    InvalidDocumentTransitionError,
)

def create_reviewer(db_session):
    from uuid import uuid4
    from app.core.roles import UserRole
    from app.models.user import User

    user = User(
        name="Test Reviewer",
        email=f"{uuid4().hex}@example.com",
        role=UserRole.ADMIN.value,
    )

    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)

    return user

def create_document(db_session, review_status="pending_review"):

    from uuid import uuid4
    from app.models.document import Document

    document = Document(
        title="PCOS Research Document",
        original_filename="pcos.txt",
        file_type=".txt",
        file_hash=uuid4().hex + "a" * 32,
        source="Test Source",
        description="Test document",
        status="processed",
        review_status=review_status,
        page_count=1,
    )

    db_session.add(document)
    db_session.commit()
    db_session.refresh(document)

    return document


def test_pending_document_can_be_approved(db_session):

    service = EvidenceGovernanceService()

    document = create_document(db_session)
    reviewer = create_reviewer(db_session)

    reviewed = service.review_document(
        db=db_session,
        document_id=document.id,
        reviewer_id=reviewer.id,
        decision=ReviewDecision.APPROVE,
        notes="Source reviewed.",
    )

    assert reviewed.review_status == "approved"
    assert reviewed.is_active is True


def test_pending_document_can_be_rejected(db_session):

    service = EvidenceGovernanceService()

    document = create_document(db_session)
    reviewer = create_reviewer(db_session)

    reviewed = service.review_document(
        db=db_session,
        document_id=document.id,
        reviewer_id=reviewer.id,
        decision=ReviewDecision.REJECT,
        notes="Insufficient source provenance.",
    )

    assert reviewed.review_status == "rejected"
    assert reviewed.is_active is False


def test_approved_document_cannot_be_reviewed_again(db_session):

    service = EvidenceGovernanceService()

    document = create_document(
        db_session,
        review_status="approved",
    )
    reviewer = create_reviewer(db_session)
    with pytest.raises(
        InvalidDocumentTransitionError
    ):

        service.review_document(
            db=db_session,
            document_id=document.id,
            reviewer_id=reviewer.id,
            decision=ReviewDecision.REJECT,
        )


def test_rejected_document_cannot_be_retrieved(db_session):

    from sqlalchemy import select

    from app.models.document_chunk import DocumentChunk
    from app.models.document import Document

    document = create_document(
        db_session,
        review_status="rejected",
    )

    chunk = DocumentChunk(
        document_id=document.id,
        chunk_index=0,
        page_number=1,
        content="Test PCOS evidence content",
        embedding=[0.1] * 384,
    )

    db_session.add(chunk)
    db_session.commit()

    statement = (
        select(Document)
        .where(
            Document.id == document.id,
            Document.review_status == "approved",
            Document.is_active.is_(True),
        )
    )

    result = db_session.scalars(statement).first()

    assert result is None


def test_audit_log_created_after_review(db_session):

    from app.models.evidence_audit_log import EvidenceAuditLog
    from sqlalchemy import select

    service = EvidenceGovernanceService()

    document = create_document(db_session)
    reviewer = create_reviewer(db_session)
    service.review_document(
        db=db_session,
        document_id=document.id,
        reviewer_id=reviewer.id,
        decision=ReviewDecision.APPROVE,
        notes="Approved after source validation.",
    )

    audit = db_session.scalars(
        select(EvidenceAuditLog).where(
            EvidenceAuditLog.document_id == document.id
        )
    ).first()

    assert audit is not None
    assert audit.action == "approve"