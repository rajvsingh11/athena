# Database design

**Observed:** PostgreSQL connection setup, SQLAlchemy models, and Alembic revisions are present. No live database state was inspected.

## Current entities

### `users`

`backend/app/models/user.py` defines integer primary key, name, unique email, nullable password hash, timestamp, and one-to-one relationship to profile. Authentication registration stores a hash; the legacy `user_service.create_user` path creates a user without a password hash. The corresponding users router is not active.

### `profiles`

`backend/app/models/profile.py` defines integer primary key, unique required `user_id` foreign key to users with cascade delete, and nullable date of birth, gender, activity level, dietary preference, and fitness goal. It also has created and updated timestamps. Profile service uses `model_dump(exclude_unset=True)` for partial updates.

## Persistence and migration artifacts

`backend/app/db/database.py` builds a PostgreSQL+psycopg SQLAlchemy URL from settings and exposes `SessionLocal` and `get_db()`. Alembic configuration and three revision scripts are under `backend/alembic.ini` and `backend/migration/versions/` (singular `migration`). `database/init.sql` defines a users table separately.

## Schema/source mismatches to review

- `database/init.sql` defines users without `password_hash`, while the ORM and migration history add it.
- The baseline migration alters `users.created_at` and assumes a users table already exists; its provenance/initialization path is not clear from the inspected artifacts.
- The root README says migrations live at `migrations/`; actual path is `backend/migration/`.
- The ORM `User.password_hash` is nullable, which supports legacy records but needs an explicit policy.

## Proposed future data boundaries

Research Epoch 2 proposes distinct concepts for general profile, health profile, conversation history, selected memories, consent, and the medical knowledge index. These are not current tables. Sensitive health fields, consent, retention, correction/deletion, and audit rules require decisions before schema/API design.
