from molotov import scenario

@scenario(100)
async def test_root(session):
    async with session.get("http://localhost:8000") as resp:
        assert resp.status == 200
        data = await resp.json()
        assert data["status"] == "ok"


