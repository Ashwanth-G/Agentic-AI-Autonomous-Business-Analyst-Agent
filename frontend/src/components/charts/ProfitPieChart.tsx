import { PieChart, Pie, Cell, ResponsiveContainer, Tooltip, Legend } from 'recharts';
import { formatCurrency } from '@/utils';
import type { Product } from '@/types';

interface ProfitPieChartProps {
  products: Product[];
}

const COLORS = [
  'hsl(222, 47%, 51%)',
  'hsl(262, 47%, 51%)',
  'hsl(192, 47%, 51%)',
  'hsl(142, 47%, 51%)',
  'hsl(42, 47%, 51%)',
  'hsl(22, 47%, 51%)',
];

export function ProfitPieChart({ products }: ProfitPieChartProps) {
  const profitableProducts = products.filter((p) => p.profit > 0).slice(0, 6);

  const data = profitableProducts.map((product) => ({
    name: product.name,
    value: product.profit,
  }));

  return (
    <ResponsiveContainer width="100%" height={350}>
      <PieChart>
        <Pie
          data={data}
          cx="50%"
          cy="50%"
          labelLine={false}
          label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
          outerRadius={100}
          fill="#8884d8"
          dataKey="value"
        >
          {data.map((_, index) => (
            <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
          ))}
        </Pie>
        <Tooltip
          contentStyle={{
            backgroundColor: 'hsl(var(--card))',
            border: '1px solid hsl(var(--border))',
            borderRadius: '12px',
            padding: '12px',
          }}
          formatter={(value: number) => formatCurrency(value)}
        />
        <Legend
          wrapperStyle={{
            paddingTop: '20px',
            fontSize: '12px',
          }}
        />
      </PieChart>
    </ResponsiveContainer>
  );
}
