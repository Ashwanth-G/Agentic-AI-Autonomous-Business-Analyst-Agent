# Autonomous Business Analyst AI Dashboard

A production-grade, enterprise-level React dashboard application for business analytics and AI-powered recommendations. Built with modern technologies and following best practices for scalability, maintainability, and performance.

## ✨ Features

### 📊 Dashboard Overview
- Real-time KPI cards displaying Total Revenue, Total Cost, Net Profit, and Profit Margin
- Company status badge (Profit/Loss indicator)
- Financial health visualization
- Quick insights panel with key metrics

### 📈 Product Performance
- Comprehensive product table with sorting and highlighting
- Revenue bar chart visualization (top 10 products)
- Profit contribution pie chart
- Best and worst performer identification
- Detailed metrics for each product

### 🚨 Loss Detection
- Automated identification of loss-making products
- AI-generated explanations for losses
- Negative margin highlighting in red
- Detailed financial metrics for each loss-making product
- Actionable insights

### 💡 Strategy Recommendations
- Target profit percentage input
- AI-generated strategic recommendations
- Difficulty level indicators (low/medium/high)
- Impact assessment and timeline estimates
- Scenario comparison with projections

### 📄 Reports
- One-click report generation
- Comprehensive business summary
- Top performers analysis
- Loss products summary
- AI recommendations export
- Download functionality (text format)

## 🛠 Tech Stack

- **React 18** - UI library
- **TypeScript** - Type safety
- **Vite** - Build tool and dev server
- **React Router** - Client-side routing
- **Tailwind CSS** - Utility-first styling
- **shadcn/ui** - High-quality component library
- **Recharts** - Data visualization
- **Axios** - HTTP client
- **Lucide React** - Icon library

## 📁 Project Structure

```
src/
├── components/
│   ├── ui/              # Reusable UI components (shadcn/ui style)
│   │   ├── Alert.tsx
│   │   ├── Badge.tsx
│   │   ├── Button.tsx
│   │   ├── Card.tsx
│   │   ├── Input.tsx
│   │   ├── Loading.tsx
│   │   └── Table.tsx
│   ├── charts/          # Chart components
│   │   ├── ProfitPieChart.tsx
│   │   └── RevenueBarChart.tsx
│   └── dashboard/       # Dashboard-specific components
│       ├── KpiCard.tsx
│       ├── ProductTable.tsx
│       ├── ScenarioComparison.tsx
│       └── StrategyCard.tsx
├── hooks/               # Custom React hooks
│   ├── useAsync.ts      # Async operation handling
│   └── useTheme.ts      # Theme management
├── layout/              # Layout components
│   ├── Layout.tsx
│   ├── Navbar.tsx
│   └── Sidebar.tsx
├── pages/               # Page components
│   ├── DashboardPage.tsx
│   ├── LossDetectionPage.tsx
│   ├── ProductsPage.tsx
│   ├── RecommendationsPage.tsx
│   └── ReportsPage.tsx
├── services/            # API services
│   └── api.ts           # Axios API client
├── types/               # TypeScript type definitions
│   └── index.ts
├── utils/               # Utility functions
│   └── index.ts
├── App.tsx              # Main app component with routing
├── main.tsx             # Application entry point
└── index.css            # Global styles and theme variables
```

## 🚀 Getting Started

### Prerequisites

- Node.js 18+ and npm/yarn/pnpm
- Running FastAPI backend (see Backend Setup below)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd autonomous-business-analyst-dashboard
```

2. Install dependencies:
```bash
npm install
# or
yarn install
# or
pnpm install
```

3. Create environment file:
```bash
cp .env.example .env
```

4. Update `.env` with your backend URL:
```env
VITE_API_BASE_URL=http://localhost:8000
```

5. Start the development server:
```bash
npm run dev
# or
yarn dev
# or
pnpm dev
```

6. Open your browser to `http://localhost:5173`

## 🔌 Backend API Integration

The **live backend** for this dashboard is the Python FastAPI server in the project root:

- **File**: `../api.py` (same repo, parent folder)
- **Run from repo root**: `uvicorn api:app --reload --port 8000`
- **Full setup**: see **[CONNECTING.md](../CONNECTING.md)** in the repo root.

The application expects a FastAPI backend with the following endpoints:

### API Endpoints

#### `GET /api/overview`
Returns overview statistics.

**Response:**
```typescript
{
  totalRevenue: number;
  totalCost: number;
  netProfit: number;
  profitMargin: number;
  status: 'profit' | 'loss';
}
```

#### `GET /api/products`
Returns list of all products.

**Response:**
```typescript
[
  {
    id: string;
    name: string;
    category: string;
    revenue: number;
    cost: number;
    profit: number;
    margin: number;
    units: number;
  }
]
```

#### `GET /api/loss-products`
Returns list of loss-making products with AI analysis.

**Response:**
```typescript
[
  {
    id: string;
    name: string;
    category: string;
    revenue: number;
    cost: number;
    profit: number;
    margin: number;
    units: number;
    reason: string;  // AI-generated explanation
  }
]
```

#### `POST /api/recommendation`
Generates AI-powered strategies based on target profit.

**Request:**
```typescript
{
  targetProfit: number;  // Target profit percentage
}
```

**Response:**
```typescript
{
  targetProfit: number;
  strategies: [
    {
      id: string;
      title: string;
      description: string;
      impact: string;
      difficulty: 'low' | 'medium' | 'high';
      timeline: string;
    }
  ];
  scenarios: [
    {
      name: string;
      revenue: number;
      cost: number;
      profit: number;
      margin: number;
    }
  ];
}
```

#### `GET /api/report`
Generates comprehensive business report.

**Response:**
```typescript
{
  generatedAt: string;  // ISO date string
  summary: {
    overview: Overview;
    topProducts: Product[];
    lossProducts: LossProduct[];
    recommendations: string[];
  };
}
```

## 🎨 Design System

### Colors
- **Primary:** Professional blue (#3b5998)
- **Success:** Green for profits
- **Destructive:** Red for losses and errors
- **Muted:** Subtle gray for secondary information

### Typography
- **Display Font:** Outfit (headings and emphasis)
- **Body Font:** Sora (readable and modern)

### Theme
- Dark mode and light mode support
- Smooth transitions between themes
- Persistent theme preference

## 🔧 Development

### Build for Production
```bash
npm run build
```

### Preview Production Build
```bash
npm run preview
```

### Lint Code
```bash
npm run lint
```

## 📦 Key Dependencies

- `react` & `react-dom` - UI framework
- `react-router-dom` - Routing
- `axios` - HTTP requests
- `recharts` - Charts
- `lucide-react` - Icons
- `tailwindcss` - Styling
- `typescript` - Type safety

## 🎯 Features Highlights

### State Management
- Custom `useAsync` hook for API calls
- Loading, error, and success states
- Type-safe data handling

### Error Handling
- User-friendly error messages
- API error interception
- Graceful degradation

### Responsive Design
- Mobile-first approach
- Grid-based layouts
- Adaptive navigation

### Performance
- Code splitting with React Router
- Lazy loading where appropriate
- Optimized re-renders

### Accessibility
- Semantic HTML
- ARIA labels
- Keyboard navigation support

## 🔒 Best Practices

- **TypeScript:** Full type coverage for reliability
- **Component Modularity:** Reusable, single-responsibility components
- **Clean Architecture:** Clear separation of concerns
- **CSS Organization:** Utility-first with Tailwind
- **API Layer:** Centralized service with error handling
- **Custom Hooks:** Encapsulated logic for reusability

## 📝 License

This project is licensed under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a pull request

## 📧 Support

For issues or questions, please open an issue on GitHub or contact the development team.

---

Built with ❤️ using React, TypeScript, and modern web technologies.
