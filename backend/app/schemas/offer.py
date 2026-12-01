from pydantic import BaseModel


class OfferShort(BaseModel):
    id: int
    name: str