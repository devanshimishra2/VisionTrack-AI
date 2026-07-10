"use client";

import Link from 'next/link';
import { ArrowRight, Shield, Video, Waves } from 'lucide-react';
import { motion } from 'framer-motion';

import { Badge } from '@/components/badge';
import { Button } from '@/components/button';
import { Card, CardDescription, CardTitle } from '@/components/card';

const features = [
  'Multi-camera ingestion',
  'YOLOv11 detection and tracking',
  'Cross-camera re-identification',
  'AI-generated investigation reports',
];

export default function LandingPage() {
  return (
    <main className="min-h-screen overflow-hidden px-6 py-8 text-white lg:px-12">
      <section className="mx-auto max-w-7xl rounded-[2rem] border border-white/10 bg-white/5 p-8 shadow-2xl shadow-cyan-950/20 backdrop-blur lg:p-12">
        <div className="flex flex-col gap-10 lg:flex-row lg:items-center lg:justify-between">
          <div className="max-w-2xl">
            <Badge>Enterprise AI Surveillance Platform</Badge>
            <h1 className="mt-6 text-5xl font-bold tracking-tight lg:text-7xl">
              VisionTrack AI turns video streams into searchable intelligence.
            </h1>
            <p className="mt-6 text-lg leading-8 text-slate-300">
              Monitor CCTV, RTSP, webcams, uploads, and cloud storage with production-grade detection, tracking, re-ID, OCR, alerts, and natural language search.
            </p>
            <div className="mt-8 flex flex-wrap gap-4">
              <Link href="/auth/sign-in"><Button>Sign In <ArrowRight size={16} className="ml-2" /></Button></Link>
              <Link href="/dashboard"><Button variant="secondary">Open Dashboard</Button></Link>
            </div>
          </div>
          <div className="grid gap-4 sm:grid-cols-2 lg:w-[420px]">
            <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.1 }}>
              <Card>
                <Shield className="text-cyan-300" />
                <CardTitle className="mt-4">Secure by design</CardTitle>
                <CardDescription>JWT auth, RBAC, rate limiting, CORS, and controlled uploads.</CardDescription>
              </Card>
            </motion.div>
            <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.2 }}>
              <Card>
                <Video className="text-amber-300" />
                <CardTitle className="mt-4">Video-first workflow</CardTitle>
                <CardDescription>Upload, process, search, and review evidence from one interface.</CardDescription>
              </Card>
            </motion.div>
            <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.3 }}>
              <Card>
                <Waves className="text-emerald-300" />
                <CardTitle className="mt-4">Live intelligence</CardTitle>
                <CardDescription>Timelines, heatmaps, movement paths, and camera health monitoring.</CardDescription>
              </Card>
            </motion.div>
            <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.4 }}>
              <Card>
                <CardTitle>Coverage</CardTitle>
                <CardDescription>{features.join(' · ')}</CardDescription>
              </Card>
            </motion.div>
          </div>
        </div>
      </section>
    </main>
  );
}
