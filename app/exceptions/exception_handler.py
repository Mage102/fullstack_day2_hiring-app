from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.exceptions.custom_exceptions import HiringAppException


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(HiringAppException)
    async def hiring_app_exception_handler(request: Request, exc: HiringAppException):
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": exc.message, "path": request.url.path},
        )
