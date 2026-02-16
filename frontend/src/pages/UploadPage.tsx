import { useState } from 'react';
import { Upload, CheckCircle, AlertCircle } from 'lucide-react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/Card';
import { Button } from '@/components/ui/Button';
import { Alert, AlertDescription, AlertTitle } from '@/components/ui/Alert';
import { apiService } from '@/services/api';

export function UploadPage() {
  const [sales, setSales] = useState<File | null>(null);
  const [costs, setCosts] = useState<File | null>(null);
  const [products, setProducts] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState<{ message: string; files: string[] } | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!sales && !costs && !products) {
      setError('Select at least one CSV file.');
      return;
    }
    setError(null);
    setSuccess(null);
    setLoading(true);
    try {
      const result = await apiService.uploadData({
        sales: sales ?? undefined,
        costs: costs ?? undefined,
        products: products ?? undefined,
      });
      setSuccess(result);
      setSales(null);
      setCosts(null);
      setProducts(null);
      (e.target as HTMLFormElement).reset();
    } catch (err: unknown) {
      setError((err as { message?: string })?.message ?? 'Upload failed.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold font-display">Upload Data</h1>
        <p className="text-muted-foreground mt-1">
          Upload CSV files to refresh analysis. Pipeline will re-run on next view.
        </p>
      </div>

      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Upload className="h-5 w-5" />
            CSV Upload
          </CardTitle>
          <p className="text-sm text-muted-foreground">
            Upload one or more of: sales.csv, costs.csv, products.csv. Existing data for that file is replaced. After upload, Dashboard, Loss Detection, and other pages will use the new data.
          </p>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="grid gap-4 sm:grid-cols-3">
              <div>
                <label className="block text-sm font-medium mb-1">Sales (sales.csv)</label>
                <input
                  type="file"
                  accept=".csv"
                  className="block w-full text-sm text-muted-foreground file:mr-4 file:rounded-lg file:border-0 file:bg-primary file:px-4 file:py-2 file:text-primary-foreground"
                  onChange={(e) => setSales(e.target.files?.[0] ?? null)}
                />
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">Costs (costs.csv)</label>
                <input
                  type="file"
                  accept=".csv"
                  className="block w-full text-sm text-muted-foreground file:mr-4 file:rounded-lg file:border-0 file:bg-primary file:px-4 file:py-2 file:text-primary-foreground"
                  onChange={(e) => setCosts(e.target.files?.[0] ?? null)}
                />
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">Products (products.csv)</label>
                <input
                  type="file"
                  accept=".csv"
                  className="block w-full text-sm text-muted-foreground file:mr-4 file:rounded-lg file:border-0 file:bg-primary file:px-4 file:py-2 file:text-primary-foreground"
                  onChange={(e) => setProducts(e.target.files?.[0] ?? null)}
                />
              </div>
            </div>
            {error && (
              <Alert variant="destructive">
                <AlertCircle className="h-4 w-4" />
                <AlertTitle>Error</AlertTitle>
                <AlertDescription>{error}</AlertDescription>
              </Alert>
            )}
            {success && (
              <Alert className="border-green-500/50 bg-green-500/5">
                <CheckCircle className="h-4 w-4 text-green-600" />
                <AlertTitle>Upload complete</AlertTitle>
                <AlertDescription>
                  {success.message}. Updated: {success.files.join(', ')}. Refresh Loss Detection and other pages to see new results.
                </AlertDescription>
              </Alert>
            )}
            <Button type="submit" disabled={loading || (!sales && !costs && !products)}>
              {loading ? 'Uploading...' : 'Upload'}
            </Button>
          </form>
        </CardContent>
      </Card>
    </div>
  );
}
