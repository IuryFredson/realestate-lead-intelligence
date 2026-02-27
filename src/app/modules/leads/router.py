from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.modules.leads.schema import LeadCreate, LeadOut
from app.modules.leads.service import LeadService

router = APIRouter(prefix="/leads", tags=["leads"])
service = LeadService()


@router.post("", response_model=LeadOut, status_code=201)
async def create_lead(payload: LeadCreate, db: AsyncSession = Depends(get_db)):
    lead = await service.create_lead(db, payload)
    return lead


@router.get("", response_model=list[LeadOut])
async def list_leads(db: AsyncSession = Depends(get_db)):
    leads = await service.list_leads(db, limit=50)
    return leads