'use client';

import {
  CategoryScale,
  Chart as ChartJS,
  LineElement,
  LinearScale,
  PointElement,
  Tooltip,
  Filler,
} from 'chart.js';
import { Line } from 'react-chartjs-2';

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Tooltip, Filler);

const data = {
  labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
  datasets: [
    {
      label: 'Detections',
      data: [82, 91, 117, 138, 129, 164, 176],
      borderColor: '#22d3ee',
      backgroundColor: 'rgba(34, 211, 238, 0.15)',
      tension: 0.35,
      fill: true,
    },
  ],
};

export function TrendChart() {
  return <Line data={data} options={{ responsive: true, plugins: { legend: { display: false } } }} />;
}
