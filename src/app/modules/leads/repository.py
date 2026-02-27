from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.leads.model import Lead


class LeadRepository:
    async def create(self, db: AsyncSession, lead: Lead) -> Lead:
        db.add(lead)
        return lead

    async def list_latest(self, db: AsyncSession, limit: int = 50) -> list[Lead]:
        result = await db.execute(select(Lead).order_by(Lead.id.desc()).limit(limit))
        return list(result.scalars())