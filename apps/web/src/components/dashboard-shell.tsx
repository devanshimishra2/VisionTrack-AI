"use client";

import type { PropsWithChildren } from 'react';

import { AuthGate } from '@/components/auth-gate';
import { Sidebar } from '@/components/sidebar';
import { Topbar } from '@/components/topbar';

export function DashboardShell({ children }: PropsWithChildren) {
  return (
    <AuthGate>
      <div className="min-h-screen bg-slate-950 text-slate-100 lg:flex">
        <Sidebar />
        <div className="flex min-h-screen flex-1 flex-col">
          <Topbar />
          <main className="flex-1 p-6 lg:p-8">{children}</main>
        </div>
      </div>
    </AuthGate>
  );
}
