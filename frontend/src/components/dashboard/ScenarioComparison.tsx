import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/Card';
import { formatCurrency, formatPercentage } from '@/utils';
import type { Scenario } from '@/types';

interface ScenarioComparisonProps {
  scenarios: Scenario[];
}

export function ScenarioComparison({ scenarios }: ScenarioComparisonProps) {
  return (
    <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
      {scenarios.map((scenario, index) => (
        <Card key={index} className="animate-fade-in">
          <CardHeader>
            <CardTitle className="text-base">{scenario.name}</CardTitle>
          </CardHeader>
          <CardContent className="space-y-2">
            <div className="flex justify-between items-center">
              <span className="text-sm text-muted-foreground">Revenue</span>
              <span className="font-medium">{formatCurrency(scenario.revenue)}</span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-sm text-muted-foreground">Cost</span>
              <span className="font-medium">{formatCurrency(scenario.cost)}</span>
            </div>
            <div className="flex justify-between items-center border-t pt-2 mt-2">
              <span className="text-sm font-medium">Profit</span>
              <span className="font-bold text-success">{formatCurrency(scenario.profit)}</span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-sm font-medium">Margin</span>
              <span className="font-bold text-primary">{formatPercentage(scenario.margin)}</span>
            </div>
          </CardContent>
        </Card>
      ))}
    </div>
  );
}
