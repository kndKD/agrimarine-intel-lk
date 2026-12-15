from fastapi import FastAPI, status
from fastapi.responses import JSONResponse
import psycopg
import redis

from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json",
)


@app.get("/api/v1/health", tags=["System"])
def health_check():
    db_status = "down"
    redis_status = "down"

    try:
        with psycopg.connect(
            host=settings.postgres_host,
            port=settings.postgres_port,
            dbname=settings.postgres_db,
            user=settings.postgres_user,
            password=settings.postgres_password,
            connect_timeout=3,
        ) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1;")
                db_status = "up"
    except Exception:
        db_status = "down"

    try:
        r = redis.Redis(
            host=settings.redis_host,
            port=settings.redis_port,
            password=settings.redis_password,
            socket_connect_timeout=3,
        )
        if r.ping():
            redis_status = "up"
    except Exception:
        redis_status = "down"

    overall_ok = db_status == "up" and redis_status == "up"
    payload = {
        "service": settings.app_name,
        "version": settings.app_version,
        "status": "healthy" if overall_ok else "degraded",
        "dependencies": {
            "postgres_postgis": db_status,
            "redis": redis_status,
        },
    }
    return JSONResponse(
        content=payload,
        status_code=status.HTTP_200_OK if overall_ok else status.HTTP_503_SERVICE_UNAVAILABLE,
    )