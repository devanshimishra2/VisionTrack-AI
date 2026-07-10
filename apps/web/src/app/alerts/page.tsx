"use client";

import { useEffect, useState } from 'react';

import { Card, CardDescription, CardTitle } from '@/components/card';
import { apiFetch } from '@/lib/api';
import { useAuth } from '@/lib/auth';

type AlertItem = { id: number; alert_type: string; severity: string; message: string };

export default function AlertsPage() {
  const { token } = useAuth();
  const [alerts, setAlerts] = useState<AlertItem[]>([]);

  useEffect(() => {
    if (!token) return;
    void apiFetch<AlertItem[]>('/alerts', undefined, token).then(setAlerts).catch(() => setAlerts([]));
  }, [token]);

  return (
    <div className="space-y-6">
      <Card>
        <CardTitle>Alerts</CardTitle>
        <CardDescription>Restricted zones, abandonment, crowding, and anomaly notifications.</CardDescription>
      </Card>
      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
        {alerts.map((alert) => (
          <Card key={alert.id}>
            <CardTitle>{alert.alert_type}</CardTitle>
            <CardDescription>{alert.severity} · {alert.message}</CardDescription>
          </Card>
        ))}
      </div>
    </div>
  );
}
