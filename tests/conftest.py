from collections.abc import AsyncGenerator
from typing import Final

import fastapi
import httpx
import pytest_asyncio

from app import app

TEST_BASE_URL: Final = "http://test"


@pytest_asyncio.fixture
async def test_app() -> fastapi.FastAPI:
    return app.create_app()


@pytest_asyncio.fixture
async def client(
    test_app: fastapi.FastAPI,
) -> AsyncGenerator[httpx.AsyncClient, None]:
    transport = httpx.ASGITransport(app=test_app)
    async with httpx.AsyncClient(
        transport=transport,
        base_url=TEST_BASE_URL,
    ) as async_client:
        yield async_client
