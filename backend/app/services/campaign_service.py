from app.services.keitaro_mock import keitaro_mock as keitaro
from app.db.models import CampaignLog
from sqlalchemy.ext.asyncio import AsyncSession

async def create_campaign_with_streams(db: AsyncSession, name: str, geo: str, offer_id: int):
    domains = await keitaro.list_domains()
    groups = await keitaro.list_groups()
    source_id = 836
    
    domain_id = domains[0]["id"]
    group_id = groups[0]["id"]
    
    campaign_payload = {
        "name": name,
        "domain_id": domain_id,
        "group_id": group_id,
        "source_id": source_id,
        "type": "position",
        "cost_type": "CPC",
        "cost_value": 0
    }
    campaign = await keitaro.create_campaign(campaign_payload)
    campaign_id = campaign["id"]
    
    flow1_payload = {
        "campaign_id": campaign_id,
        "name": "Geo Google",
        "type": "regular",
        "schema": "redirect",
        "action_type": "http",
        "action_payload": "https://google.com",
        "filters": [{"name": "country", "mode": "accept", "payload": [geo]}]
    }
    await keitaro.create_stream(flow1_payload)
    
    flow2_payload = {
        "campaign_id": campaign_id,
        "name": "Офферы",
        "type": "default",
        "schema": "landings",
        "offers": [{"offer_id": offer_id, "share": 100, "state": "active"}]
    }
    await keitaro.create_stream(flow2_payload)
    
    log = CampaignLog(keitaro_campaign_id=campaign_id, name=name, geo=geo, offer_id=offer_id)
    db.add(log)
    await db.commit()
    
    return campaign