import Link from 'next/link';

import { Badge } from '@/components/badge';
import { navigationItems } from '@/lib/nav';
import { cn } from '@/lib/utils';

export function Sidebar() {
  return (
    <aside className="hidden min-h-screen w-72 border-r border-white/10 bg-slate-950/90 p-6 lg:flex lg:flex-col">
      <Link href="/" className="mb-8 text-2xl font-bold tracking-tight text-white">
        VisionTrack AI
      </Link>
      <Badge className="mb-6 w-fit">Enterprise surveillance intelligence</Badge>
      <nav className="space-y-2">
        {navigationItems.map((item) => {
          const Icon = item.icon;
          return (
            <Link
              key={item.href}
              href={item.href}
              className={cn('flex items-center gap-3 rounded-2xl px-4 py-3 text-sm text-slate-300 transition hover:bg-white/5 hover:text-white')}
            >
              <Icon size={16} />
              {item.label}
            </Link>
          );
        })}
      </nav>
    </aside>
  );
}
