import { render, screen } from '@testing-library/react';

import { MetricCard } from '@/components/metric-card';

describe('MetricCard', () => {
  it('renders the label and compact number', () => {
    render(<MetricCard label="Total Videos" value={4821} delta="+12%" />);

    expect(screen.getByText('Total Videos')).not.toBeNull();
    expect(screen.getByText(/4.8K/i)).not.toBeNull();
    expect(screen.getByText('+12%')).not.toBeNull();
  });
});
