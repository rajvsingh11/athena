#Router
from fastapi import APIRouter

# from app.api.v1.users import router as user_router (Replaced by /auth/register & /auth/me provided by auth router)
from app.api.v1.auth import router as auth_router
from app.api.v1.health import router as health_router
from app.api.v1.profiles import router as profile_router
from app.api.v1.health_profile import router as health_profile_router
from app.api.v1.documents import router as document_router
from app.api.v1.retrieval import router as retrieval_router
from app.api.v1.admin import router as admin_router
from app.api.v1.rag import router as rag_router

api_router = APIRouter(
    prefix="/api/v1",
)

# api_router.include_router(user_router)

api_router.include_router(health_router)
api_router.include_router(auth_router)
api_router.include_router(profile_router)
api_router.include_router(health_profile_router)
api_router.include_router(document_router)
api_router.include_router(retrieval_router)
api_router.include_router(admin_router)
api_router.include_router(rag_router)