export interface CampaignCreateRequest {
  name: string;
  geo: string;
  offer_id: number;
}

export interface CampaignCreateResponse {
  campaign_id: number;
  name: string;
  geo: string;
  offer_id: number;
  link: string;
}

export interface Offer {
  id: number;
  name: string;
  weight: number;
}

export interface Flow {
  id: number;
  name: string;
  offers: Offer[];
}

export interface CampaignDetail {
  campaign_id: number;
  name: string;
  geo: string | null;
  flows: Flow[];
}

export interface OfferResponse {
  status: string;
  offers: Array<{ offer_id: number; share: number; state: string }>;
}