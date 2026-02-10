import { useEffect } from 'react';
import { DollarSign, TrendingDown, TrendingUp, Percent } from 'lucide-react';
import { KpiCard } from '@/components/dashboard/KpiCard';
import { Badge } from '@/components/ui/Badge';
import { Loading } from '@/components/ui/Loading';
import { Alert, AlertDescription, AlertTitle } from '@/components/ui/Alert';
import { useAsync } from '@/hooks/useAsync';
import { apiService } from '@/services/api';
import { formatCurrency, formatPercentage } from '@/utils';

export function DashboardPage() {
  const { data: overview, loading, error, execute } = useAsync();

  useEffect(() => {
    execute(() => apiService.getOverview());
  }, [execute]);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-96">
        <Loading text="Loading dashboard..." />
      </div>
    );
  }

  if (error) {
    return (
      <Alert variant="destructive">
        <AlertTitle>Error Loading Dashboard</AlertTitle>
        <AlertDescription>{error.message}</AlertDescription>
      </Alert>
    );
  }

  if (!overview) return null;

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold font-display">Dashboard Overview</h1>
          <p className="text-muted-foreground mt-1">
            Monitor your business performance in real-time
          </p>
        </div>
        <Badge
          variant={overview.status === 'profit' ? 'success' : 'destructive'}
          className="text-sm px-4 py-2"
        >
          {overview.status === 'profit' ? '✓ Profitable' : '⚠ Loss Making'}
        </Badge>
      </div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        <KpiCard
          title="Total Revenue"
          value={formatCurrency(overview.totalRevenue)}
          icon={DollarSign}
        />
        <KpiCard
          title="Total Cost"
          value={formatCurrency(overview.totalCost)}
          icon={TrendingDown}
        />
        <KpiCard
          title="Net Profit"
          value={formatCurrency(overview.netProfit)}
          icon={TrendingUp}
        />
        <KpiCard
          title="Profit Margin"
          value={formatPercentage(overview.profitMargin)}
          icon={Percent}
        />
      </div>

      <div className="grid gap-6 md:grid-cols-2">
        <div className="rounded-xl border border-border bg-card p-6">
          <h3 className="text-lg font-semibold mb-4">Financial Health</h3>
          <div className="space-y-3">
            <div className="flex justify-between items-center">
              <span className="text-sm text-muted-foreground">Revenue to Cost Ratio</span>
              <span className="font-medium">
                {(overview.totalRevenue / overview.totalCost).toFixed(2)}:1
              </span>
            </div>
            <div className="w-full bg-muted rounded-full h-2">
              <div
                className="bg-primary h-2 rounded-full transition-all"
                style={{
                  width: `${Math.min((overview.profitMargin / 50) * 100, 100)}%`,
                }}
              />
            </div>
            <p className="text-xs text-muted-foreground">
              {overview.profitMargin >= 20
                ? 'Excellent profit margin'
                : overview.profitMargin >= 10
                ? 'Good profit margin'
                : overview.profitMargin > 0
                ? 'Moderate profit margin'
                : 'Negative profit margin - immediate action required'}
            </p>
          </div>
        </div>

        <div className="rounded-xl border border-border bg-card p-6">
          <h3 className="text-lg font-semibold mb-4">Quick Insights</h3>
          <div className="space-y-3">
            <div className="flex items-start gap-3">
              <div className="rounded-lg bg-primary/10 p-2">
                <TrendingUp className="h-4 w-4 text-primary" />
              </div>
              <div>
                <p className="text-sm font-medium">Revenue Performance</p>
                <p className="text-xs text-muted-foreground">
                  Total revenue: {formatCurrency(overview.totalRevenue)}
                </p>
              </div>
            </div>
            <div className="flex items-start gap-3">
              <div className="rounded-lg bg-destructive/10 p-2">
                <TrendingDown className="h-4 w-4 text-destructive" />
              </div>
              <div>
                <p className="text-sm font-medium">Cost Analysis</p>
                <p className="text-xs text-muted-foreground">
                  Total costs: {formatCurrency(overview.totalCost)}
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
