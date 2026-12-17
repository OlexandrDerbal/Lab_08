import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

import httpx

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from domain_app.models import InsufficientStock
from .routes import router
from fastapi_offline import FastAPIOffline

from store_db.database import DB, engine_for, sessions


def create_app(path: Path = DB, base_url: str = "http://127.0.0.1:8000") -> FastAPI:
    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        engine = engine_for(path)
        app.state.factory = sessions(engine)
        try:
            async with httpx.AsyncClient(base_url=base_url, trust_env=False) as client:
                app.state.client = client
                app.state.gate = asyncio.Semaphore(3)
                yield
        finally:
            engine.dispose()

    app = FastAPIOffline(title="Інтернет-магазин", version="0.8.0",
                         description="Каталог товарів та облік запасів",
                         lifespan=lifespan)
    @app.exception_handler(LookupError)
    async def missing(request: Request, exc: LookupError) -> JSONResponse:
        return JSONResponse({"detail": str(exc)}, status_code=404)

    @app.exception_handler(InsufficientStock)
    async def shortage(request: Request, exc: InsufficientStock) -> JSONResponse:
        return JSONResponse({"detail": str(exc)}, status_code=409)

    app.include_router(router)
    return app


app = create_app()
