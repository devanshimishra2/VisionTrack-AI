import type { Metadata } from 'next';
import { Space_Grotesk } from 'next/font/google';
import type { PropsWithChildren } from 'react';

import { AuthProvider } from '@/lib/auth';
import { ThemeProvider } from '@/components/theme-provider';
import './globals.css';

const spaceGrotesk = Space_Grotesk({ subsets: ['latin'], variable: '--font-space-grotesk' });

export const metadata: Metadata = {
  title: 'VisionTrack AI',
  description: 'AI-powered multi-camera video analytics and surveillance platform',
};

export default function RootLayout({ children }: PropsWithChildren) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className={spaceGrotesk.className}>
        <ThemeProvider>
          <AuthProvider>{children}</AuthProvider>
        </ThemeProvider>
      </body>
    </html>
  );
}
