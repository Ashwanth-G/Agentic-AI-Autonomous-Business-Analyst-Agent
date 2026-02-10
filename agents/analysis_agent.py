"""
Analysis Agent
Performs quantitative analysis on business data
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple


class AnalysisAgent:
    """
    Autonomous agent for analyzing business performance metrics
    Identifies trends, patterns, and key insights
    """
    
    def __init__(self, data: pd.DataFrame):
        self.data = data
        self.analysis_results = {}
        
    def compute_overall_metrics(self) -> Dict:
        """
        Calculate company-wide financial metrics
        Returns: Dictionary with overall performance metrics
        """
        print("\n📊 Analysis Agent: Computing overall metrics...")
        
        metrics = {
            'total_revenue': self.data['revenue'].sum(),
            'total_cost': self.data['total_cost'].sum(),
            'total_profit': self.data['profit'].sum(),
            'total_units_sold': int(self.data['units_sold'].sum()),
            'num_products': self.data['product_id'].nunique(),
            'num_months': self.data['month'].nunique()
        }
        
        # Calculate overall profit margin
        if metrics['total_revenue'] > 0:
            metrics['overall_profit_margin'] = (
                metrics['total_profit'] / metrics['total_revenue'] * 100
            )
        else:
            metrics['overall_profit_margin'] = 0
        
        # Determine if company is profitable
        metrics['is_profitable'] = metrics['total_profit'] > 0
        metrics['profit_status'] = 'PROFIT' if metrics['is_profitable'] else 'LOSS'
        
        self.analysis_results['overall_metrics'] = metrics
        
        print(f"   ✓ Total Revenue: ${metrics['total_revenue']:,.2f}")
        print(f"   ✓ Total Cost: ${metrics['total_cost']:,.2f}")
        print(f"   ✓ Total Profit: ${metrics['total_profit']:,.2f}")
        print(f"   ✓ Profit Margin: {metrics['overall_profit_margin']:.2f}%")
        print(f"   ✓ Status: {metrics['profit_status']}")
        
        return metrics
    
    def identify_loss_products(self) -> List[Dict]:
        """
        Identify products that are losing money
        Returns: List of loss-making products with details
        """
        print("\n🔍 Analysis Agent: Identifying loss-making products...")
        
        # Aggregate by product
        product_summary = self.data.groupby(['product_id', 'product_name']).agg({
            'revenue': 'sum',
            'total_cost': 'sum',
            'profit': 'sum',
            'units_sold': 'sum'
        }).reset_index()
        
        # Identify loss products
        loss_products = product_summary[product_summary['profit'] < 0]
        
        loss_list = []
        for _, row in loss_products.iterrows():
            loss_info = {
                'product_id': row['product_id'],
                'product_name': row['product_name'],
                'total_revenue': row['revenue'],
                'total_cost': row['total_cost'],
                'total_loss': abs(row['profit']),
                'units_sold': int(row['units_sold']),
                'loss_per_unit': abs(row['profit']) / row['units_sold'] if row['units_sold'] > 0 else 0
            }
            loss_list.append(loss_info)
            print(f"   ⚠️  {row['product_name']}: Loss of ${abs(row['profit']):,.2f}")
        
        if not loss_list:
            print("   ✓ No loss-making products found")
        
        self.analysis_results['loss_products'] = loss_list
        return loss_list
    
    def rank_products_by_performance(self) -> Tuple[List[Dict], List[Dict]]:
        """
        Rank products by profitability
        Returns: (top_performers, bottom_performers)
        """
        print("\n📈 Analysis Agent: Ranking products by performance...")
        
        # Aggregate by product
        product_summary = self.data.groupby(['product_id', 'product_name']).agg({
            'revenue': 'sum',
            'profit': 'sum',
            'units_sold': 'sum'
        }).reset_index()
        
        # Calculate profit margin
        product_summary['profit_margin'] = (
            product_summary['profit'] / product_summary['revenue'] * 100
        ).replace([np.inf, -np.inf], 0).fillna(0)
        
        # Sort by profit
        product_summary = product_summary.sort_values('profit', ascending=False)
        
        # Get top 3 and bottom 3
        top_performers = []
        for _, row in product_summary.head(3).iterrows():
            top_performers.append({
                'product_id': row['product_id'],
                'product_name': row['product_name'],
                'total_profit': row['profit'],
                'total_revenue': row['revenue'],
                'profit_margin': row['profit_margin'],
                'units_sold': int(row['units_sold'])
            })
            print(f"   🏆 Top: {row['product_name']} - Profit: ${row['profit']:,.2f}")
        
        bottom_performers = []
        for _, row in product_summary.tail(3).iterrows():
            bottom_performers.append({
                'product_id': row['product_id'],
                'product_name': row['product_name'],
                'total_profit': row['profit'],
                'total_revenue': row['revenue'],
                'profit_margin': row['profit_margin'],
                'units_sold': int(row['units_sold'])
            })
            print(f"   📉 Bottom: {row['product_name']} - Profit: ${row['profit']:,.2f}")
        
        self.analysis_results['top_performers'] = top_performers
        self.analysis_results['bottom_performers'] = bottom_performers
        
        return top_performers, bottom_performers
    
    def analyze_trends(self) -> Dict:
        """
        Analyze sales and profit trends over time
        Returns: Dictionary with trend analysis
        """
        print("\n📉 Analysis Agent: Analyzing trends...")
        
        # Aggregate by month
        monthly_summary = self.data.groupby('month').agg({
            'revenue': 'sum',
            'profit': 'sum',
            'units_sold': 'sum'
        }).reset_index()
        
        # Calculate month-over-month growth
        monthly_summary['revenue_growth'] = monthly_summary['revenue'].pct_change() * 100
        monthly_summary['profit_growth'] = monthly_summary['profit'].pct_change() * 100
        
        trends = {
            'monthly_data': monthly_summary.to_dict('records'),
            'avg_revenue_growth': monthly_summary['revenue_growth'].mean(),
            'avg_profit_growth': monthly_summary['profit_growth'].mean(),
            'revenue_trend': 'increasing' if monthly_summary['revenue_growth'].mean() > 0 else 'decreasing',
            'profit_trend': 'increasing' if monthly_summary['profit_growth'].mean() > 0 else 'decreasing'
        }
        
        self.analysis_results['trends'] = trends
        
        print(f"   ✓ Revenue trend: {trends['revenue_trend']}")
        print(f"   ✓ Profit trend: {trends['profit_trend']}")
        
        return trends
    
    def run_full_analysis(self) -> Dict:
        """
        Execute complete analysis pipeline
        Returns: Complete analysis results
        """
        print("\n" + "="*60)
        print("🤖 ANALYSIS AGENT ACTIVATED")
        print("="*60)
        
        self.compute_overall_metrics()
        self.identify_loss_products()
        self.rank_products_by_performance()
        self.analyze_trends()
        
        print("\n✅ Analysis Agent: Analysis complete!")
        return self.analysis_results
    
    def get_results(self) -> Dict:
        """Return analysis results"""
        return self.analysis_results
