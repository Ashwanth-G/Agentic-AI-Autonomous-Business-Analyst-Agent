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

export function RecommendationsPage() {
  const [targetProfit, setTargetProfit] = useState('');
  const { data: recommendation, loading, error, execute } = useAsync();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const profit = parseFloat(targetProfit);
    if (isNaN(profit) || profit <= 0) {
      return;
    }
    await execute(() => apiService.getRecommendation({ targetProfit: profit }));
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
          <form onSubmit={handleSubmit} className="flex gap-4">
            <div className="flex-1">
              <Input
                type="number"
                placeholder="Enter target profit percentage (e.g., 25)"
                value={targetProfit}
                onChange={(e) => setTargetProfit(e.target.value)}
                min="0"
                step="0.01"
                required
              />
            </div>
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
