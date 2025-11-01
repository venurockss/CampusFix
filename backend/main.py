from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.db.session import init_db
from app.api.routes.auth import router as auth_router
from app.api.routes.users import router as users_router
from app.api.routes.issues import router as issues_router
from app.api.routes.feedback import router as feedback_router
from app.api.routes.notifications import router as notifications_router
from app.api.routes.admin import router as admin_router
# from prisma import Prisma

# db = Prisma()


def get_application() -> FastAPI:
    application = FastAPI(
        title="CampusFix API",
        version="1.0.0",
        description="Backend API for CampusFix mobile app",
    )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_allow_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
        expose_headers=["*"],
    )

    # Routers
    application.include_router(auth_router, prefix="/api/auth", tags=["auth"])
    application.include_router(users_router, prefix="/api/users", tags=["users"])
    application.include_router(issues_router, prefix="/api/issues", tags=["issues"])
    application.include_router(feedback_router, prefix="/api/feedback", tags=["feedback"])
    application.include_router(notifications_router, prefix="/api/notifications", tags=["notifications"])
    application.include_router(admin_router, prefix="/api/admin", tags=["admin"])

    # Startup & Shutdown events
    @application.on_event("startup")
    async def on_startup() -> None:
        init_db()
    #     await db.connect()

    # @application.on_event("shutdown")
    # async def on_shutdown() -> None:
    #     await db.disconnect()

    return application


app = get_application()
