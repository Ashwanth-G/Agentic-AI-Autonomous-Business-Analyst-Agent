import { useEffect } from 'react';
import { AlertTriangle } from 'lucide-react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/Card';
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/Table';
import { Badge } from '@/components/ui/Badge';
import { Loading } from '@/components/ui/Loading';
import { Alert, AlertDescription, AlertTitle } from '@/components/ui/Alert';
import { useAsync } from '@/hooks/useAsync';
import { apiService } from '@/services/api';
import { formatCurrency, formatPercentage } from '@/utils';

export function LossDetectionPage() {
  const { data: lossProducts, loading, error, execute } = useAsync();

  useEffect(() => {
    execute(() => apiService.getLossProducts());
  }, [execute]);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-96">
        <Loading text="Analyzing loss-making products..." />
      </div>
    );
  }

  if (error) {
    return (
      <Alert variant="destructive">
        <AlertTitle>Error Loading Loss Detection</AlertTitle>
        <AlertDescription>{error.message}</AlertDescription>
      </Alert>
    );
  }

  if (!lossProducts || lossProducts.length === 0) {
    return (
      <div className="space-y-6">
        <div>
          <h1 className="text-3xl font-bold font-display">Loss Detection</h1>
          <p className="text-muted-foreground mt-1">
            Identify and analyze products with negative margins
          </p>
        </div>
        <Alert variant="success">
          <AlertTitle>Great News!</AlertTitle>
          <AlertDescription>
            No loss-making products detected. All products are generating positive returns.
          </AlertDescription>
        </Alert>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold font-display">Loss Detection</h1>
        <p className="text-muted-foreground mt-1">
          Identify and analyze products with negative margins
        </p>
      </div>

      <Alert variant="destructive">
        <AlertTitle>
          <AlertTriangle className="h-4 w-4 inline mr-2" />
          {lossProducts.length} Loss-Making Product{lossProducts.length > 1 ? 's' : ''} Detected
        </AlertTitle>
        <AlertDescription>
          Immediate attention required to prevent further losses
        </AlertDescription>
      </Alert>

      <div className="grid gap-4">
        {lossProducts.map((product) => (
          <Card key={product.id} className="animate-fade-in border-destructive/50">
            <CardHeader>
              <div className="flex items-start justify-between">
                <div>
                  <CardTitle className="text-xl">{product.name}</CardTitle>
                  <p className="text-sm text-muted-foreground mt-1">{product.category}</p>
                </div>
                <Badge variant="destructive">Loss Making</Badge>
              </div>
            </CardHeader>
            <CardContent>
              <div className="grid gap-4 md:grid-cols-2">
                <div className="space-y-3">
                  <h4 className="font-semibold text-sm">Financial Metrics</h4>
                  <div className="rounded-lg border border-border overflow-hidden">
                    <Table>
                      <TableBody>
                        <TableRow>
                          <TableCell className="font-medium">Revenue</TableCell>
                          <TableCell className="text-right">{formatCurrency(product.revenue)}</TableCell>
                        </TableRow>
                        <TableRow>
                          <TableCell className="font-medium">Cost</TableCell>
                          <TableCell className="text-right">{formatCurrency(product.cost)}</TableCell>
                        </TableRow>
                        <TableRow>
                          <TableCell className="font-medium">Profit/Loss</TableCell>
                          <TableCell className="text-right text-destructive font-bold">
                            {formatCurrency(product.profit)}
                          </TableCell>
                        </TableRow>
                        <TableRow>
                          <TableCell className="font-medium">Margin</TableCell>
                          <TableCell className="text-right text-destructive font-bold">
                            {formatPercentage(product.margin)}
                          </TableCell>
                        </TableRow>
                      </TableBody>
                    </Table>
                  </div>
                </div>

                <div className="space-y-3">
                  <h4 className="font-semibold text-sm">AI Analysis</h4>
                  <div className="rounded-lg bg-destructive/5 border border-destructive/20 p-4">
                    <p className="text-sm text-muted-foreground mb-2 font-medium">Reason for Loss:</p>
                    <p className="text-sm">{product.reason}</p>
                  </div>
                </div>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}
