'use client';

import { Button } from '@/components/button';
import { useAuth } from '@/lib/auth';

export function Topbar() {
  const { user, logout } = useAuth();

  return (
    <header className="flex items-center justify-between border-b border-white/10 bg-slate-950/80 px-6 py-4 backdrop-blur">
      <div>
        <p className="text-xs uppercase tracking-[0.3em] text-cyan-300">VisionTrack AI</p>
        <h1 className="mt-1 text-xl font-semibold text-white">Security Intelligence Command Center</h1>
        <p className="mt-1 text-xs text-slate-400">
          {user ? `${user.full_name} · ${user.role_name ?? 'viewer'}` : 'Not signed in'}
        </p>
      </div>
      <div className="flex items-center gap-3">
        <Button variant="secondary">Import Evidence</Button>
        <Button>New Investigation</Button>
        <Button variant="ghost" onClick={logout}>Logout</Button>
      </div>
    </header>
  );
}
