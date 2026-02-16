import { NavLink } from 'react-router-dom';
import {
  LayoutDashboard,
  TrendingUp,
  AlertTriangle,
  Lightbulb,
  FileText,
  Upload,
} from 'lucide-react';
import { cn } from '@/utils';

const navItems = [
  {
    to: '/',
    label: 'Dashboard',
    icon: LayoutDashboard,
  },
  {
    to: '/products',
    label: 'Product Performance',
    icon: TrendingUp,
  },
  {
    to: '/loss-detection',
    label: 'Loss Detection',
    icon: AlertTriangle,
  },
  {
    to: '/recommendations',
    label: 'Strategy',
    icon: Lightbulb,
  },
  {
    to: '/reports',
    label: 'Reports',
    icon: FileText,
  },
  {
    to: '/upload',
    label: 'Upload Data',
    icon: Upload,
  },
];

export function Sidebar() {
  return (
    <aside className="fixed left-0 top-0 z-40 h-screen w-64 border-r border-border bg-card transition-transform">
      <div className="flex h-full flex-col gap-2">
        <div className="flex h-16 items-center border-b border-border px-6">
          <h1 className="text-xl font-bold font-display bg-gradient-to-r from-primary to-primary/60 bg-clip-text text-transparent">
            Business AI
          </h1>
        </div>
        
        <nav className="flex-1 space-y-1 px-3 py-4">
          {navItems.map((item) => (
            <NavLink
              key={item.to}
              to={item.to}
              className={({ isActive }) =>
                cn(
                  'flex items-center gap-3 rounded-xl px-3 py-2.5 text-sm font-medium transition-all',
                  isActive
                    ? 'bg-primary text-primary-foreground shadow-sm'
                    : 'text-muted-foreground hover:bg-accent hover:text-accent-foreground'
                )
              }
            >
              <item.icon className="h-4 w-4" />
              {item.label}
            </NavLink>
          ))}
        </nav>

        <div className="border-t border-border p-4">
          <div className="rounded-xl bg-muted p-4">
            <h3 className="text-sm font-semibold mb-1">Need Help?</h3>
            <p className="text-xs text-muted-foreground">
              Contact support for assistance with your analytics.
            </p>
          </div>
        </div>
      </div>
    </aside>
  );
}
