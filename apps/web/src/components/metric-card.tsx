import { Card, CardDescription, CardTitle } from '@/components/card';
import { formatCount } from '@/lib/utils';

type MetricCardProps = {
  label: string;
  value: number;
  delta?: string;
};

export function MetricCard({ label, value, delta }: MetricCardProps) {
  return (
    <Card>
      <CardDescription>{label}</CardDescription>
      <div className="mt-4 flex items-end justify-between gap-4">
        <CardTitle>{formatCount(value)}</CardTitle>
        {delta ? <span className="text-sm text-emerald-400">{delta}</span> : null}
      </div>
    </Card>
  );
}
