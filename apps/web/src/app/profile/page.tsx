"use client";

import { Card, CardDescription, CardTitle } from '@/components/card';
import { Button } from '@/components/button';
import { useAuth } from '@/lib/auth';

export default function ProfilePage() {
  const { user, logout } = useAuth();

  return (
    <Card>
      <CardTitle>User Profile & Settings</CardTitle>
      <CardDescription>
        Manage authentication, dark mode preference, and notification settings.
      </CardDescription>
      <div className="mt-4 text-sm text-slate-300">
        <p>{user?.full_name}</p>
        <p>{user?.email}</p>
        <p>{user?.role_name ?? 'viewer'}</p>
      </div>
      <Button className="mt-6" variant="secondary" onClick={logout}>Sign out</Button>
    </Card>
  );
}
