import { useState } from 'react';
import { api } from '../api/client';
import type { CampaignCreateResponse } from '../types';

export default function CreatePage() {
  const [name, setName] = useState('');
  const [geo, setGeo] = useState('AU');
  const [offerId, setOfferId] = useState('');
  const [result, setResult] = useState<CampaignCreateResponse | null>(null);
  const [error, setError] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setResult(null);

    try {
      const res = await api.createCampaign({
        name,
        geo,
        offer_id: Number(offerId),
      });

      setResult(res);
    } catch (err: unknown) {
      if (err instanceof Error) {
        setError(err.message);
    }
    }
  };

  return (
    <div>
      <h2 className="text-2xl font-semibold mb-4">Создание кампании</h2>
      <form onSubmit={handleSubmit} className="space-y-4 max-w-md">
        <div>
          <label className="block text-sm font-medium text-gray-700">Название</label>
          <input
            type="text"
            value={name}
            onChange={(e) => setName(e.target.value)}
            required
            className="mt-1 block w-full border border-gray-300 rounded p-2"
            placeholder="test_ivanov_campaign1"
          />
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700">Гео (код страны)</label>
          <input
            type="text"
            value={geo}
            onChange={(e) => setGeo(e.target.value.toUpperCase())}
            required
            className="mt-1 block w-full border border-gray-300 rounded p-2"
            placeholder="AU"
          />
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700">ID Оффера</label>
          <input
            type="number"
            value={offerId}
            onChange={(e) => setOfferId(e.target.value)}
            required
            className="mt-1 block w-full border border-gray-300 rounded p-2"
            placeholder="18001"
          />
        </div>
        <button
          type="submit"
          className="bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700"
        >
          Создать
        </button>
      </form>

      {error && (
        <div className="mt-4 p-3 bg-red-100 text-red-700 rounded border border-red-300">
          {error}
        </div>
      )}

      {result && (
        <div className="mt-4 p-4 bg-green-50 border border-green-200 rounded">
          <h3 className="font-bold text-green-800 mb-2">Кампания создана!</h3>
          <pre className="text-sm bg-white p-2 rounded border overflow-auto">
            {JSON.stringify(result, null, 2)}
          </pre>
        </div>
      )}
    </div>
  );
}