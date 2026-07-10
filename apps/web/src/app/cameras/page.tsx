"use client";

import { useEffect, useState } from 'react';

import { Button } from '@/components/button';
import { Card, CardDescription, CardTitle } from '@/components/card';
import { apiFetch } from '@/lib/api';
import { useAuth } from '@/lib/auth';

type Camera = { id: number; name: string; source_type: string; location_name?: string | null };

export default function CamerasPage() {
  const { token } = useAuth();
  const [cameras, setCameras] = useState<Camera[]>([]);
  const [name, setName] = useState('West Gate Camera');
  const [streamUrl, setStreamUrl] = useState('rtsp://example.local/stream');
  const [sourceType, setSourceType] = useState('rtsp');

  const loadCameras = async () => {
    if (!token) return;
    setCameras(await apiFetch<Camera[]>('/cameras', undefined, token));
  };

  useEffect(() => {
    void loadCameras();
  }, [token]);

  const createCamera = async () => {
    if (!token) return;
    await apiFetch('/cameras', {
      method: 'POST',
      body: JSON.stringify({ name, source_type: sourceType, stream_url: streamUrl }),
    }, token);
    await loadCameras();
  };

  return (
    <div className="space-y-6">
      <Card>
        <CardTitle>Camera Management</CardTitle>
        <CardDescription>Register source type, GPS coordinates, metadata, and operational state.</CardDescription>
        <div className="mt-6 grid gap-3 md:grid-cols-3">
          <input className="rounded-2xl border border-white/10 bg-slate-900 px-4 py-3 text-white" value={name} onChange={(event) => setName(event.target.value)} />
          <input className="rounded-2xl border border-white/10 bg-slate-900 px-4 py-3 text-white" value={streamUrl} onChange={(event) => setStreamUrl(event.target.value)} />
          <select className="rounded-2xl border border-white/10 bg-slate-900 px-4 py-3 text-white" value={sourceType} onChange={(event) => setSourceType(event.target.value)}>
            <option value="rtsp">RTSP</option>
            <option value="cctv">CCTV</option>
            <option value="webcam">Webcam</option>
            <option value="mobile">Mobile</option>
            <option value="upload">Upload</option>
          </select>
        </div>
        <Button className="mt-4" onClick={createCamera}>Save Camera</Button>
      </Card>
      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
        {cameras.map((camera) => (
          <Card key={camera.id}>
            <CardTitle>{camera.name}</CardTitle>
            <CardDescription>{camera.source_type} · {camera.location_name ?? 'No location yet'}</CardDescription>
          </Card>
        ))}
      </div>
    </div>
  );
}
