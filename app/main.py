import os
import logging
from fastapi import FastAPI

app = FastAPI(title="FastAPI Health API")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

APP_VERSION = os.getenv("APP_VERSION", "dev")


@app.get("/health")
def health():
    logger.info("health endpoint called")
    return {"status": "ok"}


@app.get("/info")
def info():
    logger.info("info endpoint called", extra={"app_version": APP_VERSION})
    return {"version": APP_VERSION}