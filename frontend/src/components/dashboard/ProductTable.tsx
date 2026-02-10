import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/Table';
import { Badge } from '@/components/ui/Badge';
import { formatCurrency, formatPercentage } from '@/utils';
import type { Product } from '@/types';
import { cn } from '@/utils';

interface ProductTableProps {
  products: Product[];
  highlightBest?: boolean;
}

export function ProductTable({ products, highlightBest = false }: ProductTableProps) {
  const sortedProducts = [...products].sort((a, b) => b.revenue - a.revenue);
  const bestProduct = highlightBest ? sortedProducts[0]?.id : null;
  const worstProduct = highlightBest
    ? sortedProducts[sortedProducts.length - 1]?.id
    : null;

  return (
    <div className="rounded-xl border border-border overflow-hidden">
      <Table>
        <TableHeader>
          <TableRow>
            <TableHead>Product</TableHead>
            <TableHead>Category</TableHead>
            <TableHead className="text-right">Units</TableHead>
            <TableHead className="text-right">Revenue</TableHead>
            <TableHead className="text-right">Cost</TableHead>
            <TableHead className="text-right">Profit</TableHead>
            <TableHead className="text-right">Margin</TableHead>
          </TableRow>
        </TableHeader>
        <TableBody>
          {sortedProducts.map((product) => (
            <TableRow
              key={product.id}
              className={cn(
                product.id === bestProduct && 'bg-success/5',
                product.id === worstProduct && 'bg-destructive/5'
              )}
            >
              <TableCell className="font-medium">
                <div className="flex items-center gap-2">
                  {product.name}
                  {product.id === bestProduct && (
                    <Badge variant="success" className="text-xs">
                      Best
                    </Badge>
                  )}
                  {product.id === worstProduct && (
                    <Badge variant="destructive" className="text-xs">
                      Worst
                    </Badge>
                  )}
                </div>
              </TableCell>
              <TableCell className="text-muted-foreground">{product.category}</TableCell>
              <TableCell className="text-right">{product.units.toLocaleString()}</TableCell>
              <TableCell className="text-right font-medium">
                {formatCurrency(product.revenue)}
              </TableCell>
              <TableCell className="text-right text-muted-foreground">
                {formatCurrency(product.cost)}
              </TableCell>
              <TableCell
                className={cn(
                  'text-right font-medium',
                  product.profit >= 0 ? 'text-success' : 'text-destructive'
                )}
              >
                {formatCurrency(product.profit)}
              </TableCell>
              <TableCell
                className={cn(
                  'text-right',
                  product.margin >= 0 ? 'text-success' : 'text-destructive'
                )}
              >
                {formatPercentage(product.margin)}
              </TableCell>
            </TableRow>
          ))}
        </TableBody>
      </Table>
    </div>
  );
}
