'use client';

import { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import type { ReactNode } from 'react';

import { Card, CardDescription, CardTitle } from '@/components/card';
import { useAuth } from '@/lib/auth';

export function AuthGate({ children }: { children: ReactNode }) {
  const router = useRouter();
  const { user, loading } = useAuth();

  useEffect(() => {
    if (!loading && !user) {
      router.replace('/auth/sign-in');
    }
  }, [loading, router, user]);

  if (loading || !user) {
    return (
      <div className="flex min-h-[60vh] items-center justify-center p-8">
        <Card className="max-w-md">
          <CardTitle>Loading secure workspace</CardTitle>
          <CardDescription>Verifying your session and fetching account context.</CardDescription>
        </Card>
      </div>
    );
  }

  return <>{children}</>;
}
