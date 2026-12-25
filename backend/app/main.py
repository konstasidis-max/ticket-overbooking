from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.api.roles_router import router as roles_router
from app.core.exceptions import (
    AppException,
    DatabaseException,
    ForbiddenException,
    NotFoundException,
    UnauthorizedException,
)

app = FastAPI(title="Ticket Overbooking API")

app.include_router(roles_router)


@app.exception_handler(NotFoundException)
async def not_found_handler(_request: Request, exc: NotFoundException) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": str(exc) or "Resource not found"})


@app.exception_handler(UnauthorizedException)
async def unauthorized_handler(_request: Request, exc: UnauthorizedException) -> JSONResponse:
    return JSONResponse(status_code=401, content={"detail": str(exc) or "Unauthorized"})


@app.exception_handler(ForbiddenException)
async def forbidden_handler(_request: Request, exc: ForbiddenException) -> JSONResponse:
    return JSONResponse(status_code=403, content={"detail": str(exc) or "Forbidden"})


@app.exception_handler(DatabaseException)
async def database_handler(_request: Request, exc: DatabaseException) -> JSONResponse:
    return JSONResponse(status_code=500, content={"detail": str(exc) or "Database error"})


@app.exception_handler(AppException)
async def app_exception_handler(_request: Request, exc: AppException) -> JSONResponse:
    return JSONResponse(status_code=400, content={"detail": str(exc) or "Application error"})