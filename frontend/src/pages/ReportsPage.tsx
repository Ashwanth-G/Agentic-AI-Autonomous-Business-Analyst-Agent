import { useState } from 'react';
import { FileText, Download } from 'lucide-react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/Card';
import { Button } from '@/components/ui/Button';
import { Loading } from '@/components/ui/Loading';
import { Alert, AlertDescription, AlertTitle } from '@/components/ui/Alert';
import { Badge } from '@/components/ui/Badge';
import { useAsync } from '@/hooks/useAsync';
import { apiService } from '@/services/api';
import { formatCurrency, formatPercentage, formatDate } from '@/utils';

export function ReportsPage() {
  const [generatedReport, setGeneratedReport] = useState<any>(null);
  const { loading, error, execute } = useAsync();

  const handleGenerateReport = async () => {
    const report = await execute(() => apiService.getReport());
    setGeneratedReport(report);
  };

  const handleDownloadPDF = () => {
    if (!generatedReport) return;

    const reportContent = `
AUTONOMOUS BUSINESS ANALYST AI - COMPREHENSIVE REPORT
Generated: ${formatDate(generatedReport.generatedAt)}
${'='.repeat(80)}

EXECUTIVE SUMMARY
${'='.repeat(80)}
Total Revenue: ${formatCurrency(generatedReport.summary.overview.totalRevenue)}
Total Cost: ${formatCurrency(generatedReport.summary.overview.totalCost)}
Net Profit: ${formatCurrency(generatedReport.summary.overview.netProfit)}
Profit Margin: ${formatPercentage(generatedReport.summary.overview.profitMargin)}
Status: ${generatedReport.summary.overview.status.toUpperCase()}

TOP PERFORMING PRODUCTS
${'='.repeat(80)}
${generatedReport.summary.topProducts.map((p: any, i: number) => 
  `${i + 1}. ${p.name} (${p.category})
   Revenue: ${formatCurrency(p.revenue)}
   Profit: ${formatCurrency(p.profit)}
   Margin: ${formatPercentage(p.margin)}
`).join('\n')}

LOSS-MAKING PRODUCTS
${'='.repeat(80)}
${generatedReport.summary.lossProducts.length > 0 
  ? generatedReport.summary.lossProducts.map((p: any, i: number) => 
      `${i + 1}. ${p.name}
   Loss: ${formatCurrency(p.profit)}
   Reason: ${p.reason}
`).join('\n')
  : 'No loss-making products detected.'}

AI RECOMMENDATIONS
${'='.repeat(80)}
${generatedReport.summary.recommendations.map((rec: string, i: number) => 
  `${i + 1}. ${rec}`).join('\n')}

${'='.repeat(80)}
End of Report
    `;

    const blob = new Blob([reportContent], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `business-report-${new Date().toISOString().split('T')[0]}.txt`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold font-display">Reports</h1>
        <p className="text-muted-foreground mt-1">
          Generate comprehensive business analytics reports
        </p>
      </div>

      <Card className="animate-fade-in">
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <FileText className="h-5 w-5 text-primary" />
            Generate Report
          </CardTitle>
        </CardHeader>
        <CardContent>
          <div className="flex items-center gap-4">
            <Button onClick={handleGenerateReport} disabled={loading} className="px-8">
              {loading ? (
                <>
                  <Loading className="mr-2" />
                  Generating...
                </>
              ) : (
                <>
                  <FileText className="h-4 w-4 mr-2" />
                  Generate New Report
                </>
              )}
            </Button>
            {generatedReport && (
              <Button variant="outline" onClick={handleDownloadPDF}>
                <Download className="h-4 w-4 mr-2" />
                Download Report
              </Button>
            )}
          </div>
        </CardContent>
      </Card>

      {error && (
        <Alert variant="destructive">
          <AlertTitle>Error Generating Report</AlertTitle>
          <AlertDescription>{error.message}</AlertDescription>
        </Alert>
      )}

      {generatedReport && (
        <div className="space-y-6 animate-fade-in">
          <Card>
            <CardHeader>
              <div className="flex items-center justify-between">
                <CardTitle>Report Summary</CardTitle>
                <Badge variant="outline">
                  {formatDate(generatedReport.generatedAt)}
                </Badge>
              </div>
            </CardHeader>
            <CardContent className="space-y-6">
              <div>
                <h3 className="text-lg font-semibold mb-3">Executive Overview</h3>
                <div className="grid gap-3 md:grid-cols-2">
                  <div className="rounded-lg border border-border p-4">
                    <p className="text-sm text-muted-foreground">Total Revenue</p>
                    <p className="text-2xl font-bold">
                      {formatCurrency(generatedReport.summary.overview.totalRevenue)}
                    </p>
                  </div>
                  <div className="rounded-lg border border-border p-4">
                    <p className="text-sm text-muted-foreground">Net Profit</p>
                    <p className="text-2xl font-bold text-success">
                      {formatCurrency(generatedReport.summary.overview.netProfit)}
                    </p>
                  </div>
                  <div className="rounded-lg border border-border p-4">
                    <p className="text-sm text-muted-foreground">Total Cost</p>
                    <p className="text-2xl font-bold">
                      {formatCurrency(generatedReport.summary.overview.totalCost)}
                    </p>
                  </div>
                  <div className="rounded-lg border border-border p-4">
                    <p className="text-sm text-muted-foreground">Profit Margin</p>
                    <p className="text-2xl font-bold text-primary">
                      {formatPercentage(generatedReport.summary.overview.profitMargin)}
                    </p>
                  </div>
                </div>
              </div>

              <div>
                <h3 className="text-lg font-semibold mb-3">Top Performers</h3>
                <div className="space-y-2">
                  {generatedReport.summary.topProducts.map((product: any, index: number) => (
                    <div
                      key={index}
                      className="flex items-center justify-between p-3 rounded-lg border border-border"
                    >
                      <div>
                        <p className="font-medium">{product.name}</p>
                        <p className="text-sm text-muted-foreground">{product.category}</p>
                      </div>
                      <div className="text-right">
                        <p className="font-medium">{formatCurrency(product.revenue)}</p>
                        <p className="text-sm text-success">{formatPercentage(product.margin)}</p>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {generatedReport.summary.recommendations.length > 0 && (
                <div>
                  <h3 className="text-lg font-semibold mb-3">Key Recommendations</h3>
                  <div className="space-y-2">
                    {generatedReport.summary.recommendations.map((rec: string, index: number) => (
                      <div
                        key={index}
                        className="flex items-start gap-3 p-3 rounded-lg bg-primary/5 border border-primary/20"
                      >
                        <span className="flex-shrink-0 w-6 h-6 rounded-full bg-primary text-primary-foreground flex items-center justify-center text-sm font-semibold">
                          {index + 1}
                        </span>
                        <p className="text-sm">{rec}</p>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </CardContent>
          </Card>
        </div>
      )}

      {!generatedReport && !loading && (
        <Card className="border-dashed animate-fade-in">
          <CardContent className="flex flex-col items-center justify-center py-12">
            <FileText className="h-12 w-12 text-muted-foreground mb-4" />
            <h3 className="text-lg font-semibold mb-2">No Report Generated</h3>
            <p className="text-sm text-muted-foreground text-center max-w-md">
              Click the "Generate New Report" button above to create a comprehensive
              business analytics report
            </p>
          </CardContent>
        </Card>
      )}
    </div>
  );
}
