"use client";

import { useEffect, useState, type FormEvent } from 'react';
import { useRouter } from 'next/navigation';

import { Button } from '@/components/button';
import { Card, CardDescription, CardTitle } from '@/components/card';
import { useAuth } from '@/lib/auth';

type Mode = 'login' | 'register';

export default function SignInPage() {
  const router = useRouter();
  const { login, register, user } = useAuth();
  const [mode, setMode] = useState<Mode>('login');
  const [email, setEmail] = useState('admin@visiontrack.ai');
  const [fullName, setFullName] = useState('VisionTrack Admin');
  const [password, setPassword] = useState('VisionTrack123!');
  const [role, setRole] = useState('admin');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (user) {
      router.replace('/dashboard');
    }
  }, [router, user]);

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setLoading(true);
    setError(null);

    try {
      if (mode === 'login') {
        await login(email, password);
      } else {
        await register({ email, full_name: fullName, password, role });
      }
      router.replace('/dashboard');
    } catch (submitError) {
      setError(submitError instanceof Error ? submitError.message : 'Authentication failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="mx-auto grid min-h-[calc(100vh-4rem)] max-w-6xl place-items-center px-6 py-10">
      <Card className="w-full max-w-2xl border-cyan-500/20 bg-slate-950/90 shadow-2xl shadow-cyan-950/20">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <CardTitle>{mode === 'login' ? 'Sign In' : 'Create demo account'}</CardTitle>
            <CardDescription>
              JWT auth is wired to the FastAPI backend. Use register once to create an admin or investigator account.
            </CardDescription>
          </div>
          <div className="flex gap-2 rounded-full border border-white/10 bg-white/5 p-1 text-xs">
            <button className={`rounded-full px-3 py-2 ${mode === 'login' ? 'bg-cyan-500 text-slate-950' : 'text-slate-300'}`} onClick={() => setMode('login')} type="button">Login</button>
            <button className={`rounded-full px-3 py-2 ${mode === 'register' ? 'bg-cyan-500 text-slate-950' : 'text-slate-300'}`} onClick={() => setMode('register')} type="button">Register</button>
          </div>
        </div>

        <form className="mt-8 grid gap-4" onSubmit={handleSubmit}>
          {mode === 'register' ? (
            <label className="grid gap-2 text-sm text-slate-300">
              Full name
              <input className="rounded-2xl border border-white/10 bg-slate-900 px-4 py-3 text-white outline-none ring-0 focus:border-cyan-500" value={fullName} onChange={(event) => setFullName(event.target.value)} />
            </label>
          ) : null}
          <label className="grid gap-2 text-sm text-slate-300">
            Email
            <input className="rounded-2xl border border-white/10 bg-slate-900 px-4 py-3 text-white outline-none ring-0 focus:border-cyan-500" type="email" value={email} onChange={(event) => setEmail(event.target.value)} />
          </label>
          <label className="grid gap-2 text-sm text-slate-300">
            Password
            <input className="rounded-2xl border border-white/10 bg-slate-900 px-4 py-3 text-white outline-none ring-0 focus:border-cyan-500" type="password" value={password} onChange={(event) => setPassword(event.target.value)} />
          </label>
          {mode === 'register' ? (
            <label className="grid gap-2 text-sm text-slate-300">
              Role
              <select className="rounded-2xl border border-white/10 bg-slate-900 px-4 py-3 text-white outline-none ring-0 focus:border-cyan-500" value={role} onChange={(event) => setRole(event.target.value)}>
                <option value="admin">Admin</option>
                <option value="investigator">Investigator</option>
                <option value="viewer">Viewer</option>
              </select>
            </label>
          ) : null}

          {error ? <p className="rounded-2xl border border-red-500/20 bg-red-500/10 px-4 py-3 text-sm text-red-200">{error}</p> : null}

          <Button type="submit" disabled={loading}>
            {loading ? 'Processing...' : mode === 'login' ? 'Sign In' : 'Create Account'}
          </Button>
        </form>
      </Card>
    </div>
  );
}
