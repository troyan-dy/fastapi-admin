from http import HTTPStatus

import httpx
import pytest


@pytest.mark.asyncio
async def test_request(client: httpx.AsyncClient) -> None:
    response = await client.get("/ping")
    assert response.status_code == HTTPStatus.OK
    assert response.text == "pong"
