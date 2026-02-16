import { useState } from 'react';
import { Sparkles } from 'lucide-react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/Card';
import { Button } from '@/components/ui/Button';
import { Input } from '@/components/ui/Input';
import { StrategyCard } from '@/components/dashboard/StrategyCard';
import { ScenarioComparison } from '@/components/dashboard/ScenarioComparison';
import { Loading } from '@/components/ui/Loading';
import { Alert, AlertDescription, AlertTitle } from '@/components/ui/Alert';
import { useAsync } from '@/hooks/useAsync';
import { apiService } from '@/services/api';
import type { StrategyFocus } from '@/types';

const STRATEGY_FOCUS_OPTIONS: { value: StrategyFocus; label: string; description: string }[] = [
  { value: 'balanced', label: 'Balanced', description: 'Mix of pricing, sales & cost strategies' },
  { value: 'pricing', label: 'Pricing focus', description: 'Optimize prices by product' },
  { value: 'sales', label: 'Sales growth', description: 'Strategies to increase volume' },
  { value: 'cost', label: 'Cost reduction', description: 'Cut costs by product' },
  { value: 'turnaround', label: 'Turnaround', description: 'Loss products & urgent fixes first' },
];

export function RecommendationsPage() {
  const [targetProfit, setTargetProfit] = useState('');
  const [strategyFocus, setStrategyFocus] = useState<StrategyFocus>('balanced');
  const { data: recommendation, loading, error, execute } = useAsync();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const profit = parseFloat(targetProfit);
    if (isNaN(profit) || profit <= 0) {
      return;
    }
    await execute(() =>
      apiService.getRecommendation({ targetProfit: profit, strategyFocus })
    );
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold font-display">Strategy Recommendations</h1>
        <p className="text-muted-foreground mt-1">
          Get AI-powered strategies to achieve your profit targets
        </p>
      </div>

      <Card className="animate-fade-in">
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Sparkles className="h-5 w-5 text-primary" />
            Target Profit Analysis
          </CardTitle>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="grid gap-4 sm:grid-cols-2">
              <div>
                <label className="mb-1 block text-sm font-medium">Target profit (%)</label>
                <Input
                  type="number"
                  placeholder="e.g. 25"
                  value={targetProfit}
                  onChange={(e) => setTargetProfit(e.target.value)}
                  min="0"
                  step="0.01"
                  required
                />
              </div>
              <div>
                <label className="mb-1 block text-sm font-medium">Strategy focus (your priority)</label>
                <select
                  value={strategyFocus}
                  onChange={(e) => setStrategyFocus(e.target.value as StrategyFocus)}
                  className="w-full rounded-lg border border-input bg-background px-3 py-2 text-sm ring-offset-background focus:outline-none focus:ring-2 focus:ring-primary focus:ring-offset-2"
                >
                  {STRATEGY_FOCUS_OPTIONS.map((opt) => (
                    <option key={opt.value} value={opt.value}>
                      {opt.label} – {opt.description}
                    </option>
                  ))}
                </select>
              </div>
            </div>
            <div className="flex gap-4">
              <Button type="submit" disabled={loading} className="px-8">
              {loading ? (
                <>
                  <Loading className="mr-2" />
                  Analyzing...
                </>
              ) : (
                'Generate Strategies'
              )}
            </Button>
            </div>
          </form>
        </CardContent>
      </Card>

      {error && (
        <Alert variant="destructive">
          <AlertTitle>Error Generating Recommendations</AlertTitle>
          <AlertDescription>{error.message}</AlertDescription>
        </Alert>
      )}

      {recommendation && (
        <>
          <div className="space-y-4">
            <h2 className="text-2xl font-bold font-display">
              Recommended Strategies for {recommendation.targetProfit}% Profit Margin
            </h2>
            <p className="text-muted-foreground text-sm">
              Focus: {STRATEGY_FOCUS_OPTIONS.find((o) => o.value === strategyFocus)?.label ?? strategyFocus}
            </p>
            <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
              {recommendation.strategies.map((strategy) => (
                <StrategyCard key={strategy.id} strategy={strategy} />
              ))}
            </div>
          </div>

          {recommendation.scenarios && recommendation.scenarios.length > 0 && (
            <div className="space-y-4">
              <h2 className="text-2xl font-bold font-display">Scenario Comparison</h2>
              <ScenarioComparison scenarios={recommendation.scenarios} />
            </div>
          )}
        </>
      )}

      {!recommendation && !loading && (
        <Card className="border-dashed animate-fade-in">
          <CardContent className="flex flex-col items-center justify-center py-12">
            <Sparkles className="h-12 w-12 text-muted-foreground mb-4" />
            <h3 className="text-lg font-semibold mb-2">Ready to Optimize</h3>
            <p className="text-sm text-muted-foreground text-center max-w-md">
              Enter your target profit margin above to receive AI-generated strategies
              tailored to your business goals
            </p>
          </CardContent>
        </Card>
      )}
    </div>
  );
}
