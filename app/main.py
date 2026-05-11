from fastapi import FastAPI, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager

from config import settings
from database import create_db_and_tables
from api.routes import students, groups
from core.exception import (
    StudentNotFoundError,
    GroupNotFoundError,
    EmailAlreadyExistsError,
    GroupNameAlreadyExistsError,
    StudentAlreadyInGroupError,
    StudentNotInGroupError
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    #обрабатываем запуск и остановку приложения
    # Действия при запуске
    create_db_and_tables()
    yield


#создание экземпляра приложения FastAPI
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    description="API для управления студентами и группами. Автор: Шефлер ВА",
    lifespan=lifespan
)

#подключение маршрутов
app.include_router(students)
app.include_router(groups)


# глобальные обработчики ошибок
@app.exception_handler(StudentNotFoundError)
@app.exception_handler(GroupNotFoundError)
async def not_found_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail, "success": False}
    )


@app.exception_handler(EmailAlreadyExistsError)
@app.exception_handler(GroupNameAlreadyExistsError)
@app.exception_handler(StudentAlreadyInGroupError)
@app.exception_handler(StudentNotInGroupError)
async def bad_request_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail, "success": False}
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"detail": exc.errors(), "success": False}
    )


@app.get("/")
async def root():
    #корневой эндпоинт: привествие
    return {
        "message": f"Добро пожаловать в {settings.APP_NAME}",
        "author": "Шефлер Валерия Александровна",
        "version": settings.APP_VERSION,
        "documentation": "/docs",
        "alternative_docs": "/redoc"
    }


@app.get("/health")
async def health_check():
    #эндпоинт проверки работоспособности
    return {"status": "healthy", "success": True}