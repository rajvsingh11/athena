import sys

from app.core.config import settings
from app.db.database import SessionLocal
from app.services.admin_service import (
    bootstrap_initial_admin,
    UserNotFoundError,
)


def main():

    email = settings.INITIAL_ADMIN_EMAIL

    if not email:
        print(
            "INITIAL_ADMIN_EMAIL is not configured."
        )
        sys.exit(1)

    db = SessionLocal()

    try:

        admin = bootstrap_initial_admin(
            db=db,
            email=email,
        )

        print(
            f"Administrator role assigned to {admin.email}"
        )

    except UserNotFoundError as exc:

        print(str(exc))
        sys.exit(1)

    finally:
        db.close()


if __name__ == "__main__":
    main()