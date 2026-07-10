'use client';

import 'leaflet/dist/leaflet.css';

import { CircleMarker, MapContainer, Marker, Popup, Polyline, TileLayer } from 'react-leaflet';

const center: [number, number] = [37.7749, -122.4194];
const path: [number, number][] = [
  [37.7749, -122.4194],
  [37.7754, -122.418],
  [37.7762, -122.4165],
];

export function MapView() {
  return (
    <div className="h-[420px] overflow-hidden rounded-3xl border border-white/10">
      <MapContainer center={center} zoom={14} scrollWheelZoom={false} className="h-full w-full">
        <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
        <Marker position={center}>
          <Popup>Camera A - Downtown perimeter</Popup>
        </Marker>
        <Polyline positions={path} pathOptions={{ color: '#22d3ee' }} />
        <CircleMarker center={[37.7762, -122.4165]} radius={18} pathOptions={{ color: '#f59e0b' }} />
      </MapContainer>
    </div>
  );
}
