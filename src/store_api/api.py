from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi_offline import FastAPIOffline

from store_db.database import DB, engine_for, sessions


def create_app(path: Path = DB) -> FastAPI:
    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        engine = engine_for(path)
        app.state.factory = sessions(engine)
        try:
            yield
        finally:
            engine.dispose()

    app = FastAPIOffline(title="Інтернет-магазин", version="0.8.0",
                         description="Каталог товарів та облік запасів",
                         lifespan=lifespan)
    return app


app = create_app()
