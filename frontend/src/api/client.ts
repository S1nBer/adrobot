import type { 
  CampaignCreateRequest, 
  CampaignCreateResponse, 
  CampaignDetail, 
  OfferResponse 
} from '../types';

const API_URL = 'http://localhost:8001/api';

export const api = {
  async createCampaign(data: CampaignCreateRequest): Promise<CampaignCreateResponse> {
    const res = await fetch(`${API_URL}/campaigns`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data),
    });
    
    if (!res.ok) {
        throw new Error(await res.text())
    };

    return res.json();
  },

  async getCampaign(id: number): Promise<CampaignDetail> {
    const res = await fetch(`${API_URL}/campaigns/${id}`);

    if (!res.ok) {
        throw new Error(await res.text())
    };

    return res.json();
  },

  async addOffer(campaignId: number, flowId: number, offerId: number): Promise<OfferResponse> {
    const res = await fetch(`${API_URL}/campaigns/${campaignId}/offers`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ flow_id: flowId, offer_id: offerId, weight: 100 }),
    });

    if (!res.ok) {
        throw new Error(await res.text())
    };

    return res.json();
  },

  async removeOffer(campaignId: number, offerId: number): Promise<OfferResponse> {
    const res = await fetch(`${API_URL}/campaigns/${campaignId}/offers/${offerId}`, {
      method: 'DELETE',
    });

    if (!res.ok) {
        throw new Error(await res.text());
    }

    return res.json();
  },
};