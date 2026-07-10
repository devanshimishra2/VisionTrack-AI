"use client";

import { useEffect, useState } from 'react';

import { Button } from '@/components/button';
import { Card, CardDescription, CardTitle } from '@/components/card';
import { apiFetch, uploadVideo } from '@/lib/api';
import { useAuth } from '@/lib/auth';

type VideoItem = { id: number; title: string; file_name: string; status: string };

export default function VideosPage() {
  const { token } = useAuth();
  const [videos, setVideos] = useState<VideoItem[]>([]);
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [message, setMessage] = useState<string | null>(null);

  const loadVideos = async () => {
    if (!token) return;
    const result = await apiFetch<VideoItem[]>('/videos', undefined, token);
    setVideos(result);
  };

  useEffect(() => {
    void loadVideos();
  }, [token]);

  const handleUpload = async () => {
    if (!token || !selectedFile) return;
    setMessage('Uploading...');
    await uploadVideo(selectedFile, token);
    setSelectedFile(null);
    await loadVideos();
    setMessage('Upload queued for AI processing.');
  };

  return (
    <div className="space-y-6">
      <Card>
        <CardTitle>Video Upload & Library</CardTitle>
        <CardDescription>Ingest RTSP streams, uploads, and cloud videos with metadata and status tracking.</CardDescription>
        <div className="mt-6 flex flex-wrap items-center gap-3">
          <input type="file" accept="video/*" onChange={(event) => setSelectedFile(event.target.files?.[0] ?? null)} />
          <Button onClick={handleUpload} disabled={!selectedFile}>Upload Video</Button>
        </div>
        {message ? <p className="mt-4 text-sm text-cyan-300">{message}</p> : null}
      </Card>
      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
        {videos.map((video) => (
          <Card key={video.id}>
            <CardTitle>{video.title}</CardTitle>
            <CardDescription>{video.file_name} · {video.status}</CardDescription>
          </Card>
        ))}
      </div>
    </div>
  );
}
