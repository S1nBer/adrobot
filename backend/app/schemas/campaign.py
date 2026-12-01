from datetime import datetime

from pydantic import BaseModel, Field


class CampaignCreateRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=255, examples=["test_ivanov_campaign1"])
    geo: str = Field(..., min_length=2, max_length=8, examples=["AU"])
    offer_id: int = Field(..., gt=0)


class CampaignCreateResponse(BaseModel):
    campaign_id: int
    name: str
    geo: str
    offer_id: int
    link: str | None = None


class OfferItem(BaseModel):
    id: int
    name: str
    weight: float = 100.0


class FlowInfo(BaseModel):
    id: int
    name: str
    offers: list[OfferItem]


class CampaignDetail(BaseModel):
    campaign_id: int
    name: str
    geo: str | None
    flows: list[FlowInfo]
    # Служебные поля для редактирования
    group_id: int | None = None
    source_id: int | None = None
    domain_id: int | None = None


class AddOfferRequest(BaseModel):
    flow_id: int
    offer_id: int
    weight: float = Field(default=100.0, ge=0, le=100)