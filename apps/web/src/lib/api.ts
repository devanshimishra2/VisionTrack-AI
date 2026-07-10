export type AuthUser = {
  id: number;
  email: string;
  full_name: string;
  is_active: boolean;
  role_name: string | null;
  created_at?: string | null;
};

export type LoginResponse = {
  access_token: string;
  token_type: string;
};

const baseUrl = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000/api';

export async function apiFetch<T>(path: string, init?: RequestInit, token?: string): Promise<T> {
  const isFormData = init?.body instanceof FormData;
  const headers = new Headers(init?.headers);
  if (!isFormData && !headers.has('Content-Type')) {
    headers.set('Content-Type', 'application/json');
  }
  if (token) {
    headers.set('Authorization', `Bearer ${token}`);
  }

  const response = await fetch(`${baseUrl}${path}`, {
    ...init,
    headers,
  });
  if (!response.ok) {
    throw new Error(`API request failed: ${response.status}`);
  }
  if (response.status === 204) {
    return undefined as T;
  }
  return response.json() as Promise<T>;
}

export async function loginWithPassword(email: string, password: string): Promise<LoginResponse> {
  const body = new URLSearchParams({ username: email, password });
  const response = await fetch(`${baseUrl}/auth/login`, {
    method: 'POST',
    body,
    headers: {
      'Content-Type': 'application/x-www-form-urlencoded',
    },
  });
  if (!response.ok) {
    throw new Error('Invalid credentials');
  }
  return response.json() as Promise<LoginResponse>;
}

export async function registerUser(input: {
  email: string;
  full_name: string;
  password: string;
  role: string;
}): Promise<AuthUser> {
  return apiFetch<AuthUser>('/auth/register', {
    method: 'POST',
    body: JSON.stringify(input),
  });
}

export async function fetchCurrentUser(token: string): Promise<AuthUser> {
  return apiFetch<AuthUser>('/auth/me', undefined, token);
}

export async function uploadVideo(file: File, token: string): Promise<{ id: number; title: string; status: string }> {
  const formData = new FormData();
  formData.append('file', file);
  return apiFetch('/videos/upload', {
    method: 'POST',
    body: formData,
  }, token);
}
