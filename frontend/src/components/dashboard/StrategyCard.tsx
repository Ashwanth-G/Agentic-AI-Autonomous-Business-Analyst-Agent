import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/Card';
import { Badge } from '@/components/ui/Badge';
import { Clock, Target, Zap } from 'lucide-react';
import { getDifficultyColor } from '@/utils';
import type { Strategy } from '@/types';

interface StrategyCardProps {
  strategy: Strategy;
}

export function StrategyCard({ strategy }: StrategyCardProps) {
  return (
    <Card className="animate-fade-in hover:shadow-lg transition-shadow">
      <CardHeader>
        <div className="flex items-start justify-between">
          <CardTitle className="text-lg">{strategy.title}</CardTitle>
          <Badge
            variant={
              strategy.difficulty === 'low'
                ? 'success'
                : strategy.difficulty === 'medium'
                ? 'secondary'
                : 'destructive'
            }
          >
            {strategy.difficulty}
          </Badge>
        </div>
      </CardHeader>
      <CardContent className="space-y-4">
        <p className="text-sm text-muted-foreground">{strategy.description}</p>
        
        <div className="grid gap-3">
          <div className="flex items-center gap-2 text-sm">
            <Target className="h-4 w-4 text-primary" />
            <span className="font-medium">Impact:</span>
            <span className="text-muted-foreground">{strategy.impact}</span>
          </div>
          
          <div className="flex items-center gap-2 text-sm">
            <Clock className="h-4 w-4 text-primary" />
            <span className="font-medium">Timeline:</span>
            <span className="text-muted-foreground">{strategy.timeline}</span>
          </div>
          
          <div className="flex items-center gap-2 text-sm">
            <Zap className="h-4 w-4 text-primary" />
            <span className="font-medium">Difficulty:</span>
            <span className={getDifficultyColor(strategy.difficulty)}>
              {strategy.difficulty.charAt(0).toUpperCase() + strategy.difficulty.slice(1)}
            </span>
          </div>
        </div>
      </CardContent>
    </Card>
  );
}
