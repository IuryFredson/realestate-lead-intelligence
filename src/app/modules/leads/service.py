from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.leads.model import Lead
from app.modules.leads.repository import LeadRepository
from app.modules.leads.schema import LeadCreate


class LeadService:
    def __init__(self, repo: LeadRepository | None = None) -> None:
        self._repo = repo or LeadRepository()

    async def create_lead(self, db: AsyncSession, payload: LeadCreate) -> Lead:
        lead = Lead(**payload.model_dump())

        await self._repo.create(db, lead)

        await db.commit()
        await db.refresh(lead)
        return lead

    async def list_leads(self, db: AsyncSession, limit: int = 50) -> list[Lead]:
        return await self._repo.list_latest(db, limit=limit)