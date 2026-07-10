"use client";

import { useEffect, useState } from 'react';

import { Card, CardDescription, CardTitle } from '@/components/card';
import { apiFetch } from '@/lib/api';
import { useAuth } from '@/lib/auth';

type Camera = { id: number; name: string; status: string; location_name?: string | null };

export default function LiveCamerasPage() {
  const { token } = useAuth();
  const [cameras, setCameras] = useState<Camera[]>([]);

  useEffect(() => {
    if (!token) {
      return;
    }

    void apiFetch<Camera[]>('/cameras', undefined, token).then(setCameras).catch(() => setCameras([]));
  }, [token]);

  return (
    <div className="grid gap-6 lg:grid-cols-2">
      {cameras.length ? cameras.map((camera) => (
        <Card key={camera.id}>
          <CardTitle>{camera.name}</CardTitle>
          <CardDescription>{camera.location_name ?? 'Unknown location'} · {camera.status}</CardDescription>
        </Card>
      )) : (
        <Card>
          <CardTitle>No cameras yet</CardTitle>
          <CardDescription>Create cameras in the camera management page to see live monitoring cards here.</CardDescription>
        </Card>
      )}
    </div>
  );
}
