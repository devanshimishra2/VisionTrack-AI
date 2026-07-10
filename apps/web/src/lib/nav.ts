import { Activity, AlertTriangle, Camera, LayoutDashboard, Map, Search, Shield, Upload, Users } from 'lucide-react';

export const navigationItems = [
  { label: 'Dashboard', href: '/dashboard', icon: LayoutDashboard },
  { label: 'Live Cameras', href: '/live-cameras', icon: Camera },
  { label: 'Uploads', href: '/videos', icon: Upload },
  { label: 'Cameras', href: '/cameras', icon: Users },
  { label: 'AI Search', href: '/search', icon: Search },
  { label: 'Tracking', href: '/tracking', icon: Activity },
  { label: 'Map', href: '/map', icon: Map },
  { label: 'Alerts', href: '/alerts', icon: AlertTriangle },
  { label: 'Reports', href: '/reports', icon: Shield },
];
