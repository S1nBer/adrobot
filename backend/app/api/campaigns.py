from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.schemas.campaign import CampaignCreateRequest, CampaignCreateResponse
from app.services.campaign_service import create_campaign_with_streams
from app.services.keitaro_mock import keitaro_mock as keitaro
from app.schemas.campaign import CampaignDetail, AddOfferRequest, OfferItem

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

@router.get("/campaigns/{campaign_id}", response_model=CampaignDetail)
async def get_campaign(campaign_id: int):
    campaign = await keitaro.get_campaign(campaign_id)
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
        
    flows = []
    for stream in campaign.get("streams", []):
        offers = []
        for o in stream.get("offers", []):
            offers.append({
                "id": o["offer_id"],
                "name": f"Offer {o['offer_id']}",
                "weight": o.get("share", 100)
            })
            
        flows.append({
            "id": stream["id"],
            "name": stream.get("name", "Unknown"),
            "offers": offers
        })

    geo = ""
    for stream in campaign.get("streams", []):
        for f in stream.get("filters", []):
            if f.get("name") == "country":
                geo = f.get("payload", [""])[0]
                break
        if geo: break
        
    return CampaignDetail(
        campaign_id=campaign["id"],
        name=campaign["name"],
        geo=geo,
        flows=flows,
        group_id=campaign.get("group_id"),
        source_id=campaign.get("source_id"),
        domain_id=campaign.get("domain_id")
    )

@router.post("/campaigns/{campaign_id}/offers")
async def add_offer(campaign_id: int, req: AddOfferRequest):
    stream_id = req.flow_id
    stream = await keitaro.get_stream(stream_id)
    if not stream:
        raise HTTPException(status_code=404, detail="Stream not found")
        
    offers = stream.get("offers", [])

    if any(o["offer_id"] == req.offer_id for o in offers):
        raise HTTPException(status_code=400, detail="Offer already exists in stream")
        
    offers.append({"offer_id": req.offer_id, "share": 100, "state": "active"})
    
    await keitaro.update_stream(stream_id, {"offers": offers})
    return {"status": "ok", "offers": offers}

@router.delete("/campaigns/{campaign_id}/offers/{offer_id}")
async def remove_offer(campaign_id: int, offer_id: int):
    campaign = await keitaro.get_campaign(campaign_id)
    if not campaign:
        raise HTTPException(status_code=404)
        
    for stream in campaign.get("streams", []):
        offers = stream.get("offers", [])
        if any(o["offer_id"] == offer_id for o in offers):
            # Удаляем
            new_offers = [o for o in offers if o["offer_id"] != offer_id]
            await keitaro.update_stream(stream["id"], {"offers": new_offers})
            return {"status": "ok", "offers": new_offers}
            
    raise HTTPException(status_code=404, detail="Offer not found in campaign")