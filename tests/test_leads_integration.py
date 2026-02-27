import pytest
from httpx import AsyncClient
from app.main import app

pytestmark = pytest.mark.asyncio


async def test_create_and_list_leads():
    async with AsyncClient(app=app, base_url="http://test") as client:
        r = await client.post("/leads", json={"name": "Alice", "source": "webhook"})
        assert r.status_code == 201
        lead_id = r.json()["id"]

        r2 = await client.get("/leads")
        assert r2.status_code == 200
        assert any(x["id"] == lead_id for x in r2.json())