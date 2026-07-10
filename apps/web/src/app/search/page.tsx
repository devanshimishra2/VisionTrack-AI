"use client";

import { useState } from 'react';

import { Button } from '@/components/button';
import { Card, CardDescription, CardTitle } from '@/components/card';
import { apiFetch } from '@/lib/api';
import { useAuth } from '@/lib/auth';

export default function SearchPage() {
  const { token } = useAuth();
  const [query, setQuery] = useState('Show all white SUVs after 8 PM');
  const [result, setResult] = useState<Record<string, unknown> | null>(null);

  const runSearch = async () => {
    const response = await apiFetch<Record<string, unknown>>('/ai/search-intent', {
      method: 'POST',
      body: JSON.stringify({ query }),
    }, token ?? undefined);
    setResult(response);
  };

  return (
    <Card>
      <CardTitle>AI Search</CardTitle>
      <CardDescription>Natural language search is routed to the backend AI interpretation endpoint.</CardDescription>
      <div className="mt-6 flex flex-col gap-3 md:flex-row">
        <input className="flex-1 rounded-2xl border border-white/10 bg-slate-900 px-4 py-3 text-white" value={query} onChange={(event) => setQuery(event.target.value)} />
        <Button onClick={runSearch}>Run Search</Button>
      </div>
      {result ? <pre className="mt-6 overflow-auto rounded-2xl border border-white/10 bg-slate-950 p-4 text-xs text-slate-300">{JSON.stringify(result, null, 2)}</pre> : null}
    </Card>
  );
}
