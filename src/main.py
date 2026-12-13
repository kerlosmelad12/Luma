import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from helper import get_settings
from routes.health import health   

logger = logging.getLogger("uvicorn.error")
settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # ================= STARTUP =================


    yield  # ← السيرفر شغال هنا

    # ================= SHUTDOWN =================
    # (بالعكس: اقفل اللي اتفتح آخر حاجة الأول)
    # await app.state.mqtt.stop()
  

app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    lifespan=lifespan,
)

app.include_router(health)