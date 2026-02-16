export interface Overview {
  totalRevenue: number;
  totalCost: number;
  netProfit: number;
  profitMargin: number;
  status: 'profit' | 'loss';
}

export interface Product {
  id: string;
  name: string;
  category: string;
  revenue: number;
  cost: number;
  profit: number;
  margin: number;
  units: number;
}

export interface LossProduct extends Product {
  reason: string;
}

export type StrategyFocus = 'balanced' | 'pricing' | 'sales' | 'cost' | 'turnaround';

export interface RecommendationRequest {
  targetProfit: number;
  strategyFocus?: StrategyFocus;
}

export interface Strategy {
  id: string;
  title: string;
  description: string;
  impact: string;
  difficulty: 'low' | 'medium' | 'high';
  timeline: string;
}

export interface Scenario {
  name: string;
  revenue: number;
  cost: number;
  profit: number;
  margin: number;
}

export interface RecommendationResponse {
  targetProfit: number;
  strategies: Strategy[];
  scenarios: Scenario[];
}

export interface Report {
  generatedAt: string;
  summary: {
    overview: Overview;
    topProducts: Product[];
    lossProducts: LossProduct[];
    recommendations: string[];
  };
}

export interface ApiError {
  message: string;
  status?: number;
}
