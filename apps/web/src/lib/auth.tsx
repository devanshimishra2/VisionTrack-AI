'use client';

import { createContext, useContext, useEffect, useMemo, useState, type PropsWithChildren } from 'react';

import { fetchCurrentUser, loginWithPassword, registerUser, type AuthUser } from '@/lib/api';

type AuthState = {
  user: AuthUser | null;
  token: string | null;
  loading: boolean;
  login: (email: string, password: string) => Promise<void>;
  register: (input: { email: string; full_name: string; password: string; role: string }) => Promise<void>;
  logout: () => void;
};

const STORAGE_KEY = 'visiontrack-ai-auth';

const AuthContext = createContext<AuthState | null>(null);

export function AuthProvider({ children }: PropsWithChildren) {
  const [user, setUser] = useState<AuthUser | null>(null);
  const [token, setToken] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const storedToken = window.localStorage.getItem(STORAGE_KEY);
    if (!storedToken) {
      setLoading(false);
      return;
    }

    setToken(storedToken);
    fetchCurrentUser(storedToken)
      .then(setUser)
      .catch(() => {
        window.localStorage.removeItem(STORAGE_KEY);
        setToken(null);
      })
      .finally(() => setLoading(false));
  }, []);

  const handleLogin = async (email: string, password: string) => {
    const result = await loginWithPassword(email, password);
    window.localStorage.setItem(STORAGE_KEY, result.access_token);
    setToken(result.access_token);
    setUser(await fetchCurrentUser(result.access_token));
  };

  const handleRegister = async (input: { email: string; full_name: string; password: string; role: string }) => {
    await registerUser(input);
    await handleLogin(input.email, input.password);
  };

  const logout = () => {
    window.localStorage.removeItem(STORAGE_KEY);
    setUser(null);
    setToken(null);
  };

  const value = useMemo<AuthState>(
    () => ({ user, token, loading, login: handleLogin, register: handleRegister, logout }),
    [user, token, loading],
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider');
  }
  return context;
}
