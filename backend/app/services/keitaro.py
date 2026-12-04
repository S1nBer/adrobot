from typing import Any

import httpx

from app.core.config import settings


class KeitaroError(Exception):
    """Ошибка при обращении к Keitaro API"""


class KeitaroClient:
    def __init__(self, base_url: str, api_key: str):
        self._client = httpx.AsyncClient(
            base_url=base_url.rstrip("/"),
            headers={"Api-Key": api_key},
            timeout=20.0,
        )

    async def close(self) -> None:
        await self._client.aclose()

    async def _request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: dict[str, Any] | None = None,
    ) -> Any:
        url = f"/admin_api/v1{path}"
        try:
            resp = await self._client.request(method, url, params=params, json=json)
        except httpx.RequestError as exc:
            raise KeitaroError(f"Network error: {exc}") from exc

        if resp.status_code >= 400:
            raise KeitaroError(f"{resp.status_code} {resp.text}")

        if not resp.content:
            return None
        return resp.json()

    # Справочники

    async def list_domains(self) -> list[dict[str, Any]]:
        data = await self._request("GET", "/domains")
        return data or []

    async def list_groups(self) -> list[dict[str, Any]]:
        data = await self._request("GET", "/groups")
        return data or []

    async def list_sources(self) -> list[dict[str, Any]]:
        data = await self._request("GET", "/traffic_sources")
        return data or []

    async def list_offers(self) -> list[dict[str, Any]]:
        data = await self._request("GET", "/offers")
        return data or []

    # Кампании

    async def get_campaign(self, campaign_id: int) -> dict[str, Any]:
        return await self._request("GET", f"/campaigns/{campaign_id}")

    async def create_campaign(self, payload: dict[str, Any]) -> dict[str, Any]:
        return await self._request("POST", "/campaigns", json=payload)

    async def update_campaign(self, campaign_id: int, payload: dict[str, Any]) -> dict[str, Any]:
        return await self._request("PUT", f"/campaigns/{campaign_id}", json=payload)

    async def delete_campaign(self, campaign_id: int) -> None:
        await self._request("DELETE", f"/campaigns/{campaign_id}")

    # Потоки

    async def create_stream(self, payload: dict[str, Any]) -> dict[str, Any]:
        return await self._request("POST", "/streams", json=payload)

    async def list_streams(self, campaign_id: int) -> list[dict[str, Any]]:
        data = await self._request("GET", f"/campaigns/{campaign_id}/streams")
        return data or []

    async def get_stream(self, stream_id: int) -> dict[str, Any]:
        return await self._request("GET", f"/streams/{stream_id}")

    async def update_stream(self, stream_id: int, payload: dict[str, Any]) -> dict[str, Any]:
        return await self._request("PUT", f"/streams/{stream_id}", json=payload)

    async def delete_stream(self, stream_id: int) -> None:
        await self._request("DELETE", f"/streams/{stream_id}")


keitaro = KeitaroClient(settings.KEITARO_URL, settings.KEITARO_API_KEY)