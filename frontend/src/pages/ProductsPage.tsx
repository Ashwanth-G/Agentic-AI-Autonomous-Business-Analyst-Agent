import { useEffect } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/Card';
import { ProductTable } from '@/components/dashboard/ProductTable';
import { RevenueBarChart } from '@/components/charts/RevenueBarChart';
import { ProfitPieChart } from '@/components/charts/ProfitPieChart';
import { Loading } from '@/components/ui/Loading';
import { Alert, AlertDescription, AlertTitle } from '@/components/ui/Alert';
import { useAsync } from '@/hooks/useAsync';
import { apiService } from '@/services/api';

export function ProductsPage() {
  const { data: products, loading, error, execute } = useAsync();

  useEffect(() => {
    execute(() => apiService.getProducts());
  }, [execute]);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-96">
        <Loading text="Loading products..." />
      </div>
    );
  }

  if (error) {
    return (
      <Alert variant="destructive">
        <AlertTitle>Error Loading Products</AlertTitle>
        <AlertDescription>{error.message}</AlertDescription>
      </Alert>
    );
  }

  if (!products || products.length === 0) {
    return (
      <Alert>
        <AlertTitle>No Products Found</AlertTitle>
        <AlertDescription>There are no products to display at this time.</AlertDescription>
      </Alert>
    );
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold font-display">Product Performance</h1>
        <p className="text-muted-foreground mt-1">
          Analyze individual product metrics and performance
        </p>
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        <Card className="animate-fade-in">
          <CardHeader>
            <CardTitle>Revenue by Product</CardTitle>
          </CardHeader>
          <CardContent>
            <RevenueBarChart products={products} />
          </CardContent>
        </Card>

        <Card className="animate-fade-in" style={{ animationDelay: '0.1s' }}>
          <CardHeader>
            <CardTitle>Profit Contribution</CardTitle>
          </CardHeader>
          <CardContent>
            <ProfitPieChart products={products} />
          </CardContent>
        </Card>
      </div>

      <Card className="animate-fade-in" style={{ animationDelay: '0.2s' }}>
        <CardHeader>
          <CardTitle>All Products</CardTitle>
        </CardHeader>
        <CardContent>
          <ProductTable products={products} highlightBest={true} />
        </CardContent>
      </Card>
    </div>
  );
}
