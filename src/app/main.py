from fastapi import FastAPI

from app.core.config import settings
from app.core.logging import configure_logging
from app.modules.leads.router import router as leads_router

configure_logging()

app = FastAPI(title="RealEstate Intelligence Tool", version="0.1.0")


@app.get("/health")
def health():
    return {"status": "ok", "env": settings.env}


app.include_router(leads_router)