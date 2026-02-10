"""
Recommendation Agent
Generates actionable business strategies and recommendations
"""

import pandas as pd
from typing import Dict, List
from config import Config


class RecommendationAgent:
    """
    Autonomous agent that generates strategic recommendations
    Proposes pricing, sales, and cost optimization strategies
    """
    
    def __init__(self, data: pd.DataFrame, analysis_results: Dict):
        self.data = data
        self.analysis_results = analysis_results
        self.recommendations = {}
        
    def recommend_pricing_adjustments(self) -> List[Dict]:
        """
        Recommend pricing changes for products
        Returns: List of pricing recommendations
        """
        print("\n💡 Recommendation Agent: Generating pricing strategies...")
        
        pricing_recs = []
        
        # Analyze each product
        product_summary = self.data.groupby(['product_id', 'product_name', 'unit_price']).agg({
            'revenue': 'sum',
            'profit': 'sum',
            'total_cost': 'sum',
            'units_sold': 'sum',
            'total_cost_per_unit': 'mean'
        }).reset_index()
        
        for _, product in product_summary.iterrows():
            avg_cost = product['total_cost_per_unit']
            current_price = product['unit_price']
            profit_margin = (product['profit'] / product['revenue'] * 100) if product['revenue'] > 0 else 0
            
            recommendation = {
                'product_id': product['product_id'],
                'product_name': product['product_name'],
                'current_price': current_price,
                'avg_cost_per_unit': avg_cost,
                'current_profit_margin': profit_margin
            }
            
            # Determine pricing strategy
            if product['profit'] < 0:
                # Loss-making product - needs price increase
                target_margin = 15  # Minimum viable margin
                recommended_price = avg_cost * (1 + target_margin / 100)
                price_increase = recommended_price - current_price
                price_increase_pct = (price_increase / current_price * 100)
                
                recommendation.update({
                    'action': 'INCREASE_PRICE',
                    'recommended_price': round(recommended_price, 2),
                    'price_change': round(price_increase, 2),
                    'price_change_pct': round(price_increase_pct, 2),
                    'rationale': f'Product is losing money. Price increase of {price_increase_pct:.1f}% needed to achieve minimum 15% margin.',
                    'expected_impact': 'Turn product profitable or reconsider offering'
                })
                
            elif profit_margin < 20:
                # Low margin - moderate increase
                target_margin = 20
                recommended_price = avg_cost * (1 + target_margin / 100)
                price_increase = recommended_price - current_price
                price_increase_pct = (price_increase / current_price * 100)
                
                recommendation.update({
                    'action': 'OPTIMIZE_PRICE',
                    'recommended_price': round(recommended_price, 2),
                    'price_change': round(price_increase, 2),
                    'price_change_pct': round(price_increase_pct, 2),
                    'rationale': f'Below-target margin. Moderate price increase to {target_margin}% margin recommended.',
                    'expected_impact': 'Improve profitability while maintaining competitiveness'
                })
                
            elif profit_margin > 40 and product['units_sold'] < Config.MINIMUM_SALES_THRESHOLD:
                # High margin but low volume - consider price reduction
                recommended_price = current_price * 0.95  # 5% reduction
                price_change = recommended_price - current_price
                price_change_pct = (price_change / current_price * 100)
                
                recommendation.update({
                    'action': 'REDUCE_PRICE',
                    'recommended_price': round(recommended_price, 2),
                    'price_change': round(price_change, 2),
                    'price_change_pct': round(price_change_pct, 2),
                    'rationale': f'High margin ({profit_margin:.1f}%) but low volume. Price reduction may increase sales.',
                    'expected_impact': 'Stimulate demand and increase total profit through volume'
                })
                
            else:
                # Healthy product - maintain
                recommendation.update({
                    'action': 'MAINTAIN',
                    'recommended_price': current_price,
                    'price_change': 0,
                    'price_change_pct': 0,
                    'rationale': f'Product has healthy {profit_margin:.1f}% margin. Current pricing is optimal.',
                    'expected_impact': 'Continue current strategy'
                })
            
            pricing_recs.append(recommendation)
            print(f"   ✓ {product['product_name']}: {recommendation['action']}")
        
        self.recommendations['pricing'] = pricing_recs
        return pricing_recs
    
    def recommend_sales_strategies(self) -> List[Dict]:
        """
        Recommend strategies to increase sales volume
        Returns: List of sales growth strategies
        """
        print("\n💡 Recommendation Agent: Generating sales strategies...")
        
        sales_strategies = []
        
        # Analyze product performance
        product_summary = self.data.groupby(['product_id', 'product_name']).agg({
            'units_sold': 'sum',
            'profit': 'sum',
            'discount_percent': 'mean'
        }).reset_index()
        
        for _, product in product_summary.iterrows():
            strategy = {
                'product_id': product['product_id'],
                'product_name': product['product_name'],
                'current_units_sold': int(product['units_sold']),
                'current_avg_discount': product['discount_percent']
            }
            
            if product['profit'] > 0 and product['units_sold'] > Config.MINIMUM_SALES_THRESHOLD * 2:
                # High performer - expand
                strategy.update({
                    'strategy': 'EXPAND_MARKETING',
                    'actions': [
                        'Increase marketing budget by 20%',
                        'Expand to new customer segments',
                        'Create bundled offerings',
                        'Implement referral program'
                    ],
                    'target_growth': '25-35%',
                    'investment_required': 'Medium',
                    'expected_outcome': 'Capitalize on proven success'
                })
                
            elif product['profit'] > 0 and product['units_sold'] < Config.MINIMUM_SALES_THRESHOLD:
                # Profitable but low volume
                strategy.update({
                    'strategy': 'BOOST_VISIBILITY',
                    'actions': [
                        'Launch targeted advertising campaign',
                        'Improve product placement',
                        'Offer limited-time promotions',
                        'Enhance product descriptions and imagery'
                    ],
                    'target_growth': '50-75%',
                    'investment_required': 'Low to Medium',
                    'expected_outcome': 'Increase awareness and trial'
                })
                
            elif product['profit'] < 0:
                # Loss-making - careful approach
                strategy.update({
                    'strategy': 'RESTRUCTURE_OR_EXIT',
                    'actions': [
                        'Evaluate discontinuation',
                        'Consider repositioning as premium',
                        'Seek cost reduction opportunities',
                        'Test in limited markets before scaling'
                    ],
                    'target_growth': 'N/A - Focus on profitability',
                    'investment_required': 'Minimal',
                    'expected_outcome': 'Reduce losses or exit gracefully'
                })
                
            else:
                # Moderate performer
                strategy.update({
                    'strategy': 'OPTIMIZE_CONVERSION',
                    'actions': [
                        'A/B test pricing and promotions',
                        'Improve customer reviews and testimonials',
                        'Optimize sales funnel',
                        'Enhance customer service'
                    ],
                    'target_growth': '15-25%',
                    'investment_required': 'Low',
                    'expected_outcome': 'Steady improvement'
                })
            
            sales_strategies.append(strategy)
            print(f"   ✓ {product['product_name']}: {strategy['strategy']}")
        
        self.recommendations['sales_strategies'] = sales_strategies
        return sales_strategies
    
    def recommend_cost_reductions(self) -> List[Dict]:
        """
        Recommend cost optimization strategies
        Returns: List of cost reduction opportunities
        """
        print("\n💡 Recommendation Agent: Identifying cost reduction opportunities...")
        
        cost_recs = []
        
        # Analyze cost structure by product
        product_costs = self.data.groupby(['product_id', 'product_name']).agg({
            'manufacturing_cost': 'mean',
            'shipping_cost': 'mean',
            'marketing_cost': 'mean',
            'overhead_cost': 'mean',
            'total_cost_per_unit': 'mean',
            'units_sold': 'sum'
        }).reset_index()
        
        for _, product in product_costs.iterrows():
            total_cost = product['total_cost_per_unit']
            
            # Calculate cost component percentages
            mfg_pct = (product['manufacturing_cost'] / total_cost * 100)
            shipping_pct = (product['shipping_cost'] / total_cost * 100)
            marketing_pct = (product['marketing_cost'] / total_cost * 100)
            overhead_pct = (product['overhead_cost'] / total_cost * 100)
            
            opportunities = []
            potential_savings = 0
            
            # Identify high-cost components
            if mfg_pct > 70:
                saving = product['manufacturing_cost'] * 0.10  # 10% reduction target
                opportunities.append({
                    'category': 'Manufacturing',
                    'current_cost': product['manufacturing_cost'],
                    'saving_potential': saving,
                    'actions': ['Negotiate with suppliers', 'Explore alternative materials', 'Optimize production process']
                })
                potential_savings += saving
            
            if shipping_pct > 10:
                saving = product['shipping_cost'] * 0.15  # 15% reduction target
                opportunities.append({
                    'category': 'Shipping',
                    'current_cost': product['shipping_cost'],
                    'saving_potential': saving,
                    'actions': ['Consolidate shipments', 'Negotiate carrier rates', 'Optimize packaging']
                })
                potential_savings += saving
            
            if marketing_pct > 15:
                saving = product['marketing_cost'] * 0.20  # 20% reduction target
                opportunities.append({
                    'category': 'Marketing',
                    'current_cost': product['marketing_cost'],
                    'saving_potential': saving,
                    'actions': ['Focus on high-ROI channels', 'Reduce ad spend', 'Leverage organic marketing']
                })
                potential_savings += saving
            
            cost_rec = {
                'product_id': product['product_id'],
                'product_name': product['product_name'],
                'current_total_cost': total_cost,
                'opportunities': opportunities,
                'total_potential_savings': potential_savings,
                'potential_savings_pct': (potential_savings / total_cost * 100) if total_cost > 0 else 0,
                'annual_impact': potential_savings * product['units_sold']
            }
            
            cost_recs.append(cost_rec)
            print(f"   ✓ {product['product_name']}: ${potential_savings:.2f}/unit potential savings")
        
        self.recommendations['cost_reduction'] = cost_recs
        return cost_recs
    
    def calculate_target_profit_plan(self, target_margin: float) -> Dict:
        """
        Calculate required changes to reach target profit margin
        Args:
            target_margin: Target profit margin percentage
        Returns: Action plan to reach target
        """
        print(f"\n💡 Recommendation Agent: Planning to reach {target_margin}% profit margin...")
        
        current_metrics = self.analysis_results['overall_metrics']
        current_revenue = current_metrics['total_revenue']
        current_cost = current_metrics['total_cost']
        current_margin = current_metrics['overall_profit_margin']
        
        # Calculate required profit
        target_profit = current_revenue * (target_margin / 100)
        profit_gap = target_profit - (current_revenue - current_cost)
        
        plan = {
            'current_margin': current_margin,
            'target_margin': target_margin,
            'current_profit': current_revenue - current_cost,
            'target_profit': target_profit,
            'profit_gap': profit_gap,
            'gap_percentage': (profit_gap / current_revenue * 100) if current_revenue > 0 else 0
        }
        
        # Calculate scenarios
        scenarios = []
        
        # Scenario 1: Revenue increase
        revenue_increase_needed = profit_gap / (target_margin / 100)
        revenue_increase_pct = (revenue_increase_needed / current_revenue * 100)
        scenarios.append({
            'name': 'Revenue Growth',
            'approach': 'Increase sales revenue',
            'required_change': f'${revenue_increase_needed:,.2f} ({revenue_increase_pct:.1f}%)',
            'feasibility': 'Medium' if revenue_increase_pct < 30 else 'Low',
            'timeline': '6-12 months',
            'actions': ['Expand marketing', 'Enter new markets', 'Launch new products']
        })
        
        # Scenario 2: Cost reduction
        cost_reduction_needed = profit_gap
        cost_reduction_pct = (cost_reduction_needed / current_cost * 100)
        scenarios.append({
            'name': 'Cost Optimization',
            'approach': 'Reduce operational costs',
            'required_change': f'${cost_reduction_needed:,.2f} ({cost_reduction_pct:.1f}%)',
            'feasibility': 'High' if cost_reduction_pct < 15 else 'Medium',
            'timeline': '3-6 months',
            'actions': ['Negotiate supplier contracts', 'Improve efficiency', 'Reduce waste']
        })
        
        # Scenario 3: Hybrid approach
        hybrid_revenue = revenue_increase_needed * 0.6
        hybrid_cost = cost_reduction_needed * 0.4
        scenarios.append({
            'name': 'Balanced Approach',
            'approach': 'Combine revenue growth and cost reduction',
            'required_change': f'Revenue +${hybrid_revenue:,.2f}, Costs -${hybrid_cost:,.2f}',
            'feasibility': 'High',
            'timeline': '6-9 months',
            'actions': ['Moderate sales push', 'Targeted cost cuts', 'Price optimization']
        })
        
        plan['scenarios'] = scenarios
        plan['recommended_scenario'] = 'Balanced Approach'
        
        print(f"   ✓ Profit gap: ${profit_gap:,.2f}")
        print(f"   ✓ Generated {len(scenarios)} scenarios")
        print(f"   ✓ Recommended: {plan['recommended_scenario']}")
        
        self.recommendations['target_profit_plan'] = plan
        return plan
    
    def run_full_recommendations(self) -> Dict:
        """
        Execute complete recommendation pipeline
        Returns: All recommendations
        """
        print("\n" + "="*60)
        print("🤖 RECOMMENDATION AGENT ACTIVATED")
        print("="*60)
        
        self.recommend_pricing_adjustments()
        self.recommend_sales_strategies()
        self.recommend_cost_reductions()
        self.calculate_target_profit_plan(Config.TARGET_PROFIT_MARGIN)
        
        print("\n✅ Recommendation Agent: Recommendations complete!")
        return self.recommendations
    
    def get_recommendations(self) -> Dict:
        """Return all recommendations"""
        return self.recommendations
