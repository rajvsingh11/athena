# Sprint 3 — database, ORM, and migrations

**Historical direction:** PostgreSQL, SQLAlchemy 2, reusable sessions, and Alembic migrations. Project conversation notes report completion before authentication work.

**Observed now:** PostgreSQL+psycopg URL and session dependency, SQLAlchemy `User`/`Profile` models, Alembic config, and three revision scripts exist. `database/init.sql` and migrations do not describe an obviously unified bootstrap path; see `DATABASE_DESIGN.md` and `OPEN_QUESTIONS.md`. No tests were run for this documentation task.
