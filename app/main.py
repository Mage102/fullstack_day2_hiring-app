from fastapi import FastAPI

from app.controllers.user_controller import router as user_router
from app.controllers.job_controller import router as job_router
from app.controllers.application_controller import router as application_router
from app.core.logger import setup_logging
from app.exceptions.exception_handler import register_exception_handlers
from app.middleware.cors import configure_cors
from app.middleware.logging import configure_logging


def create_app() -> FastAPI:
    setup_logging()
    app = FastAPI(title="Hiring Application Backend")

    configure_cors(app)
    configure_logging(app)
    register_exception_handlers(app)

    app.include_router(user_router)
    app.include_router(job_router)
    app.include_router(application_router)

    return app


app = create_app()
