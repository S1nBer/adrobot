import { useState } from 'react';
import CreatePage from './pages/CreatePage';
import EditPage from './pages/EditPage';

function App() {
  const [page, setPage] = useState<'create' | 'edit'>('create');

  return (
    <div className="min-h-screen bg-gray-50 p-6">
      <div className="max-w-4xl mx-auto">
        <header className="flex gap-4 mb-8 border-b pb-4">
          <button
            onClick={() => setPage('create')}
            className={`text-xl font-bold px-4 py-2 rounded ${page === 'create' ? 'bg-blue-600 text-white' : 'bg-white text-gray-700 hover:bg-gray-100'}`}
          >
            Создать кампанию
          </button>
          <button
            onClick={() => setPage('edit')}
            className={`text-xl font-bold px-4 py-2 rounded ${page === 'edit' ? 'bg-blue-600 text-white' : 'bg-white text-gray-700 hover:bg-gray-100'}`}
          >
            Редактор кампании
          </button>
        </header>

        <main className="bg-white p-6 rounded-lg shadow">
          {page === 'create' ? <CreatePage /> : <EditPage />}
        </main>
      </div>
    </div>
  );
}

export default App;