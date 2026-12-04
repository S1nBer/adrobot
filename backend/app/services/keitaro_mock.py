from typing import Any


class MockKeitaroClient:
    def __init__(self):
        self._campaigns: dict[int, dict[str, Any]] = {}
        self._streams: dict[int, dict[str, Any]] = {}
        self._campaign_id_counter = 1000
        self._stream_id_counter = 2000

    async def list_domains(self) -> list[dict[str, Any]]:
        return [{"id": 1813, "name": "kt-emulator.test"}]

    async def list_groups(self) -> list[dict[str, Any]]:
        return [{"id": 10332, "name": "FORTESTS"}]

    async def list_offers(self) -> list[dict[str, Any]]:
        return [
            {"id": 18001, "name": "18001 Detoxin [HAIR-CL]", "country": ["CL"]},
            {"id": 18002, "name": "18002 Fungiclean [PARASITE-TH]", "country": ["TH"]},
            {"id": 18003, "name": "18003 Slimora [DIET-CO]", "country": ["CO"]},
        ]

    async def create_campaign(self, payload: dict[str, Any]) -> dict[str, Any]:
        self._campaign_id_counter += 1
        campaign_id = self._campaign_id_counter
        campaign = {"id": campaign_id, **payload}
        self._campaigns[campaign_id] = campaign
        return campaign

    async def create_stream(self, payload: dict[str, Any]) -> dict[str, Any]:
        self._stream_id_counter += 1
        stream_id = self._stream_id_counter
        stream = {"id": stream_id, **payload}
        self._streams[stream_id] = stream
        return stream

    async def get_campaign(self, campaign_id: int) -> dict[str, Any]:
        return self._campaigns.get(campaign_id, {})

    async def list_streams(self, campaign_id: int) -> list[dict[str, Any]]:
        return [s for s in self._streams.values() if s.get("campaign_id") == campaign_id]

    async def update_stream(self, stream_id: int, payload: dict[str, Any]) -> dict[str, Any]:
        if stream_id in self._streams:
            self._streams[stream_id].update(payload)
            return self._streams[stream_id]
        return {}

    async def close(self):
        pass

    async def get_stream(self, stream_id: int) -> dict[str, Any]:
        return self._streams.get(stream_id, {})

    async def get_campaign(self, campaign_id: int) -> dict[str, Any]:
        campaign = self._campaigns.get(campaign_id)
        if not campaign:
            return {}
        
        streams = await self.list_streams(campaign_id)
        return {**campaign, "streams": streams}

    async def update_stream(self, stream_id: int, payload: dict[str, Any]) -> dict[str, Any]:
        if stream_id in self._streams:
            self._streams[stream_id].update(payload)
            return self._streams[stream_id]
        return {}


keitaro_mock = MockKeitaroClient()