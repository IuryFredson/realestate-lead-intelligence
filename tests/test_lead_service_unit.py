import pytest
from unittest.mock import AsyncMock

from app.modules.leads.service import LeadService
from app.modules.leads.schema import LeadCreate
from app.modules.leads.model import Lead


pytestmark = pytest.mark.asyncio


async def test_create_lead_commits_and_refreshes():
    db = AsyncMock()
    repo = AsyncMock()
    repo.create = AsyncMock()

    service = LeadService(repo=repo)
    payload = LeadCreate(name="Ana", source="webhook")

    async def _refresh(obj):
        obj.id = 123

    db.refresh.side_effect = _refresh

    lead = await service.create_lead(db, payload)

    assert isinstance(lead, Lead)
    assert lead.name == "Ana"
    assert lead.id == 123

    repo.create.assert_awaited_once()
    db.commit.assert_awaited_once()
    db.refresh.assert_awaited_once()