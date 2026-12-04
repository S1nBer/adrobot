import { useState } from 'react';
import { api } from '../api/client';
import type { CampaignDetail } from '../types';

export default function EditPage() {
  const [campaignId, setCampaignId] = useState('1001');
  const [campaign, setCampaign] = useState<CampaignDetail | null>(null);
  const [newOfferId, setNewOfferId] = useState('');
  const [error, setError] = useState('');

  const loadCampaign = async () => {
    setError('');

    try {
      const res = await api.getCampaign(Number(campaignId));

      setCampaign(res);
    } catch (err: unknown) {
      if (err instanceof Error) {
        setError(err.message);
    }
    }
  };

  const handleAddOffer = async (flowId: number) => {
    if (!newOfferId) {
        return;
    }

    try {
      await api.addOffer(Number(campaignId), flowId, Number(newOfferId));

      setNewOfferId('');
      loadCampaign();
    } catch (err: unknown) {
      if (err instanceof Error) {
        setError(err.message);
    }
    }
  };

  const handleRemoveOffer = async (offerId: number) => {
    try {
      await api.removeOffer(Number(campaignId), offerId);

      loadCampaign();
    } catch (err: unknown) {
      if (err instanceof Error) {
        setError(err.message);
    }
    }
  };

  return (
    <div>
      <h2 className="text-2xl font-semibold mb-4">Редактор кампании</h2>
      
      <div className="flex gap-2 mb-6">
        <input
          type="number"
          value={campaignId}
          onChange={(e) => setCampaignId(e.target.value)}
          className="border border-gray-300 rounded p-2 w-32"
          placeholder="ID кампании"
        />
        <button
          onClick={loadCampaign}
          className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
        >
          Загрузить
        </button>
      </div>

      {error && <div className="mb-4 p-3 bg-red-100 text-red-700 rounded">{error}</div>}

      {campaign && (
        <div className="space-y-6">
          <div className="bg-gray-50 p-4 rounded border">
            <h3 className="font-bold text-lg">{campaign.name}</h3>
            <p className="text-sm text-gray-600">ID: {campaign.campaign_id} | Geo: {campaign.geo || 'N/A'}</p>
          </div>

          {campaign.flows.map((flow) => (
            <div key={flow.id} className="border rounded p-4">
              <h4 className="font-semibold mb-2 text-blue-800">{flow.name}</h4>
              
              <div className="flex gap-2 mb-4">
                <input
                  type="number"
                  value={newOfferId}
                  onChange={(e) => setNewOfferId(e.target.value)}
                  className="border border-gray-300 rounded p-2 w-32"
                  placeholder="ID оффера"
                />
                <button
                  onClick={() => handleAddOffer(flow.id)}
                  className="bg-green-600 text-white px-3 py-1 rounded text-sm hover:bg-green-700"
                >
                  Добавить оффер
                </button>
              </div>

            {flow.offers.map((offer) => (
                <li key={offer.id} className="flex justify-between items-center bg-gray-50 p-2 rounded">
                    <span>{offer.name} (Вес: {offer.weight})</span>
                    <button
                    onClick={() => handleRemoveOffer(offer.id)}
                    className="text-red-600 text-sm hover:underline"
                    >
                    Удалить
                    </button>
                </li>
            ))}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}