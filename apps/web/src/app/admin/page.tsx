"use client";

import { useEffect, useState } from 'react';

import { Card, CardDescription, CardTitle } from '@/components/card';
import { apiFetch } from '@/lib/api';
import { useAuth } from '@/lib/auth';

type Overview = { users: number; cameras: number; videos: number; alerts: number };

export default function AdminPage() {
  const { token } = useAuth();
  const [overview, setOverview] = useState<Overview>({ users: 0, cameras: 0, videos: 0, alerts: 0 });

  useEffect(() => {
    if (!token) return;
    void apiFetch<Overview>('/admin/overview', undefined, token).then(setOverview).catch(() => setOverview({ users: 0, cameras: 0, videos: 0, alerts: 0 }));
  }, [token]);

  return (
    <Card>
      <CardTitle>Admin Panel</CardTitle>
      <CardDescription>User management, roles, audit logs, retention policies, and platform health.</CardDescription>
      <div className="mt-6 grid gap-3 sm:grid-cols-2 xl:grid-cols-4">
        <div className="rounded-2xl border border-white/10 bg-white/5 p-4">Users: {overview.users}</div>
        <div className="rounded-2xl border border-white/10 bg-white/5 p-4">Cameras: {overview.cameras}</div>
        <div className="rounded-2xl border border-white/10 bg-white/5 p-4">Videos: {overview.videos}</div>
        <div className="rounded-2xl border border-white/10 bg-white/5 p-4">Alerts: {overview.alerts}</div>
      </div>
    </Card>
  );
}
