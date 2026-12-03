from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.schemas.campaign import CampaignCreateRequest, CampaignCreateResponse
from app.services.campaign_service import create_campaign_with_streams

router = APIRouter()

@router.post("/campaigns", response_model=CampaignCreateResponse)
async def create_campaign(req: CampaignCreateRequest, db: AsyncSession = Depends(get_db)):
    try:
        campaign = await create_campaign_with_streams(db, req.name, req.geo, req.offer_id)
        return CampaignCreateResponse(
            campaign_id=campaign["id"],
            name=req.name,
            geo=req.geo,
            offer_id=req.offer_id,
            link=f"https://kt-emulator.test/redirect?cid={campaign['id']}"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))