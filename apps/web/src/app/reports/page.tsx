"use client";

import { useEffect, useState } from 'react';

import { Button } from '@/components/button';
import { Card, CardDescription, CardTitle } from '@/components/card';
import { apiFetch } from '@/lib/api';
import { useAuth } from '@/lib/auth';

type Report = { id: number; title: string; summary: string; status: string };

export default function ReportsPage() {
  const { token } = useAuth();
  const [reports, setReports] = useState<Report[]>([]);

  const loadReports = async () => {
    if (!token) return;
    setReports(await apiFetch<Report[]>('/reports', undefined, token));
  };

  useEffect(() => {
    void loadReports();
  }, [token]);

  const generateReport = async () => {
    if (!token) return;
    await apiFetch('/reports/generate', { method: 'POST' }, token);
    await loadReports();
  };

  return (
    <div className="space-y-6">
      <Card>
        <CardTitle>Investigation Reports</CardTitle>
        <CardDescription>AI-generated PDF summaries, findings, screenshots, and timelines.</CardDescription>
        <Button className="mt-4" onClick={generateReport}>Generate Investigation Report</Button>
      </Card>
      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
        {reports.map((report) => (
          <Card key={report.id}>
            <CardTitle>{report.title}</CardTitle>
            <CardDescription>{report.status} · {report.summary}</CardDescription>
          </Card>
        ))}
      </div>
    </div>
  );
}
