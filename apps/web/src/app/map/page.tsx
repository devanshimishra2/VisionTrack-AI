"use client";

import { useEffect, useState } from 'react';
import dynamic from 'next/dynamic';

import { Card, CardDescription, CardTitle } from '@/components/card';
import { apiFetch } from '@/lib/api';
import { useAuth } from '@/lib/auth';

const MapView = dynamic(() => import('@/components/map-view').then((module) => module.MapView), {
  ssr: false,
});

export default function MapPage() {
  const { token } = useAuth();
  const [summary, setSummary] = useState({ cameras: 0, movement_paths: 0, heatmaps: 0, gps_markers: 0 });

  useEffect(() => {
    if (!token) {
      return;
    }

    void apiFetch<{ cameras: unknown[]; movement_paths: unknown[]; heatmaps: unknown[]; gps_markers: unknown[] }>('/maps/summary', undefined, token)
      .then((response) => {
        setSummary({
          cameras: response.cameras.length,
          movement_paths: response.movement_paths.length,
          heatmaps: response.heatmaps.length,
          gps_markers: response.gps_markers.length,
        });
      })
      .catch(() => setSummary({ cameras: 0, movement_paths: 0, heatmaps: 0, gps_markers: 0 }));
  }, [token]);

  return (
    <div className="space-y-6">
      <Card>
        <CardTitle>Interactive Map</CardTitle>
        <CardDescription>Camera locations, entity movement paths, GPS markers, and heatmap filters.</CardDescription>
        <div className="mt-6 grid gap-3 sm:grid-cols-2 xl:grid-cols-4">
          <div className="rounded-2xl border border-white/10 bg-white/5 p-4">Cameras: {summary.cameras}</div>
          <div className="rounded-2xl border border-white/10 bg-white/5 p-4">Paths: {summary.movement_paths}</div>
          <div className="rounded-2xl border border-white/10 bg-white/5 p-4">Heatmaps: {summary.heatmaps}</div>
          <div className="rounded-2xl border border-white/10 bg-white/5 p-4">GPS markers: {summary.gps_markers}</div>
        </div>
      </Card>
      <MapView />
    </div>
  );
}
