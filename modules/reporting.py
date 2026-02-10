"""
Reporting Module
Generates comprehensive business reports with visualizations
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
from datetime import datetime
from typing import Dict
from config import Config
import os


class ReportGenerator:
    """
    Generates comprehensive business reports
    Creates visualizations and summary documents
    """
    
    def __init__(self, data: pd.DataFrame, analysis_results: Dict, 
                 reasoning_insights: Dict, recommendations: Dict,
                 validation_results: Dict, decisions: Dict):
        self.data = data
        self.analysis_results = analysis_results
        self.reasoning_insights = reasoning_insights
        self.recommendations = recommendations
        self.validation_results = validation_results
        self.decisions = decisions
        self.report_content = []
        
        # Ensure output directory exists
        Config.create_output_dir()
        
    def generate_header(self):
        """Generate report header"""
        header = f"""
{'='*80}
                    AUTONOMOUS BUSINESS ANALYST REPORT
{'='*80}
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{'='*80}

"""
        self.report_content.append(header)
        print("📄 Report: Generated header")
        
    def generate_executive_summary(self):
        """Generate executive summary section"""
        metrics = self.analysis_results['overall_metrics']
        
        summary = f"""
EXECUTIVE SUMMARY
{'-'*80}

Company Financial Status: {metrics['profit_status']}

Key Metrics:
  • Total Revenue:        ${metrics['total_revenue']:,.2f}
  • Total Cost:           ${metrics['total_cost']:,.2f}
  • Net Profit:           ${metrics['total_profit']:,.2f}
  • Profit Margin:        {metrics['overall_profit_margin']:.2f}%
  • Units Sold:           {metrics['total_units_sold']:,}
  • Product Portfolio:    {metrics['num_products']} products
  • Analysis Period:      {metrics['num_months']} months

Overall Assessment:
The company is currently {'profitable' if metrics['is_profitable'] else 'operating at a loss'}.
{'Strong performance indicates healthy operations.' if metrics['overall_profit_margin'] > 20 else 'Profitability requires improvement.'}

"""
        self.report_content.append(summary)
        print("📄 Report: Generated executive summary")
        
    def generate_detailed_analysis(self):
        """Generate detailed analysis section"""
        section = f"""
DETAILED ANALYSIS
{'-'*80}

1. OVERALL PERFORMANCE INSIGHTS
{self.reasoning_insights.get('overall_performance', 'No insights available')}

2. PRODUCT PERFORMANCE ANALYSIS

Top Performers:
"""
        for i, product in enumerate(self.analysis_results['top_performers'][:3], 1):
            section += f"""  {i}. {product['product_name']}
     - Total Profit: ${product['total_profit']:,.2f}
     - Profit Margin: {product['profit_margin']:.2f}%
     - Units Sold: {product['units_sold']:,}
"""
        
        section += "\nBottom Performers:\n"
        for i, product in enumerate(self.analysis_results['bottom_performers'][:3], 1):
            section += f"""  {i}. {product['product_name']}
     - Total Profit: ${product['total_profit']:,.2f}
     - Profit Margin: {product['profit_margin']:.2f}%
     - Units Sold: {product['units_sold']:,}
"""
        
        section += f"""
3. LOSS-MAKING PRODUCTS
{self.reasoning_insights.get('loss_products_explanation', 'No loss products identified')}

"""
        if self.analysis_results['loss_products']:
            for product in self.analysis_results['loss_products']:
                section += f"""  • {product['product_name']}
    Total Loss: ${product['total_loss']:,.2f}
    Loss per Unit: ${product['loss_per_unit']:.2f}
    Units Sold: {product['units_sold']}
"""
        
        section += f"""
4. SUCCESS FACTORS
{self.reasoning_insights.get('success_factors', 'Analysis in progress')}

5. BUSINESS TRENDS
{self.reasoning_insights.get('trend_analysis', 'Analysis in progress')}

"""
        self.report_content.append(section)
        print("📄 Report: Generated detailed analysis")
        
    def generate_recommendations_section(self):
        """Generate recommendations section"""
        section = f"""
STRATEGIC RECOMMENDATIONS
{'-'*80}

1. PRICING STRATEGIES

"""
        # Pricing recommendations
        pricing_ranked = self.decisions.get('pricing_ranked', [])
        for i, rec in enumerate(pricing_ranked[:5], 1):
            section += f"""  {i}. {rec['product_name']} - {rec['action']}
     Current Price: ${rec['current_price']:.2f}
     Recommended Price: ${rec['recommended_price']:.2f}
     Change: {rec['price_change_pct']:+.1f}%
     Rationale: {rec['rationale']}
     Priority: {rec.get('priority', 'N/A')}
     Status: {rec.get('validation_status', 'N/A')}

"""
        
        section += """2. SALES GROWTH STRATEGIES

"""
        # Sales strategies
        sales_optimal = self.decisions.get('sales_optimal', [])
        for i, strategy in enumerate(sales_optimal[:5], 1):
            section += f"""  {i}. {strategy['product_name']} - {strategy['strategy']}
     Investment Required: {strategy['investment_required']}
     Target Growth: {strategy['target_growth']}
     Timeline: {strategy.get('timeline', 'N/A')}
     Recommendation: {strategy.get('recommendation', 'N/A')}
     Key Actions:
"""
            for action in strategy['actions'][:3]:
                section += f"       • {action}\n"
            section += "\n"
        
        section += """3. COST REDUCTION INITIATIVES

"""
        # Cost reductions
        cost_prioritized = self.decisions.get('cost_prioritized', [])
        for i, cost_rec in enumerate(cost_prioritized[:5], 1):
            section += f"""  {i}. {cost_rec['product_name']}
     Current Cost per Unit: ${cost_rec['current_total_cost']:.2f}
     Potential Savings: ${cost_rec['total_potential_savings']:.2f}/unit ({cost_rec['potential_savings_pct']:.1f}%)
     Annual Impact: ${cost_rec['annual_impact']:,.2f}
     Priority: {cost_rec.get('execution_priority', 'N/A')}
     Opportunities:
"""
            for opp in cost_rec['opportunities']:
                section += f"       • {opp['category']}: Save ${opp['saving_potential']:.2f}/unit\n"
            section += "\n"
        
        self.report_content.append(section)
        print("📄 Report: Generated recommendations")
        
    def generate_target_profit_plan(self):
        """Generate target profit achievement plan"""
        plan = self.recommendations.get('target_profit_plan', {})
        selected_scenario = self.decisions.get('selected_scenario', {})
        
        section = f"""
TARGET PROFIT ACHIEVEMENT PLAN
{'-'*80}

Goal: Achieve {plan.get('target_margin', 0):.1f}% profit margin

Current State:
  • Current Profit Margin: {plan.get('current_margin', 0):.2f}%
  • Current Profit: ${plan.get('current_profit', 0):,.2f}
  • Target Profit: ${plan.get('target_profit', 0):,.2f}
  • Profit Gap: ${plan.get('profit_gap', 0):,.2f} ({plan.get('gap_percentage', 0):.1f}% of revenue)

Available Scenarios:

"""
        for i, scenario in enumerate(plan.get('scenarios', []), 1):
            section += f"""  {i}. {scenario['name']}
     Approach: {scenario['approach']}
     Required Change: {scenario['required_change']}
     Feasibility: {scenario['feasibility']}
     Timeline: {scenario['timeline']}
     Key Actions:
"""
            for action in scenario['actions']:
                section += f"       • {action}\n"
            section += "\n"
        
        if selected_scenario:
            section += f"""
RECOMMENDED SCENARIO: {selected_scenario.get('name', 'N/A')}

This scenario was selected based on:
"""
            for reason in selected_scenario.get('selection_reasoning', []):
                section += f"  • {reason}\n"
        
        section += "\n"
        self.report_content.append(section)
        print("📄 Report: Generated target profit plan")
        
    def generate_action_plan(self):
        """Generate action plan section"""
        action_plan = self.decisions.get('action_plan', {})
        
        section = f"""
PRIORITIZED ACTION PLAN
{'-'*80}

IMMEDIATE ACTIONS (1-2 weeks):
"""
        for i, action in enumerate(action_plan.get('immediate_actions', []), 1):
            section += f"""  {i}. {action['action']}
     Type: {action['type']}
     Details: {action['details']}

"""
        
        section += """SHORT-TERM ACTIONS (1-3 months):
"""
        for i, action in enumerate(action_plan.get('short_term_actions', []), 1):
            section += f"""  {i}. {action['action']}
     Type: {action['type']}
     Details: {action['details']}

"""
        
        section += """MEDIUM-TERM ACTIONS (3-6 months):
"""
        for i, action in enumerate(action_plan.get('medium_term_actions', []), 1):
            section += f"""  {i}. {action['action']}
     Type: {action['type']}
     Details: {action['details']}

"""
        
        section += """LONG-TERM ACTIONS (6-12 months):
"""
        for i, action in enumerate(action_plan.get('long_term_actions', []), 1):
            section += f"""  {i}. {action['action']}
     Type: {action['type']}
     Details: {action['details']}

"""
        
        self.report_content.append(section)
        print("📄 Report: Generated action plan")
        
    def generate_validation_summary(self):
        """Generate validation summary"""
        summary = self.validation_results.get('summary', {})
        
        section = f"""
VALIDATION SUMMARY
{'-'*80}

Recommendation Validation:
  • Total Recommendations: {summary.get('total_recommendations', 0)}
  • Approved: {summary.get('total_approved', 0)}
  • Rejected: {summary.get('total_rejected', 0)}
  • Approval Rate: {summary.get('approval_rate', 0):.1f}%

Status: {'✓ Recommendations validated and ready for execution' if summary.get('approval_rate', 0) > 70 else '⚠ Some recommendations require revision'}

"""
        if summary.get('critical_issues'):
            section += "Critical Issues:\n"
            for issue in summary['critical_issues']:
                section += f"  • {issue}\n"
        
        section += "\n"
        self.report_content.append(section)
        print("📄 Report: Generated validation summary")
        
    def create_visualizations(self):
        """Create charts and visualizations"""
        if not Config.GENERATE_CHARTS:
            return
        
        print("\n📊 Generating visualizations...")
        
        # Create figure with subplots
        fig = plt.figure(figsize=(16, 12))
        
        # 1. Product Profitability Chart
        ax1 = plt.subplot(2, 3, 1)
        product_summary = self.data.groupby('product_name').agg({
            'profit': 'sum'
        }).reset_index().sort_values('profit', ascending=False)
        
        colors = ['green' if p > 0 else 'red' for p in product_summary['profit']]
        ax1.barh(product_summary['product_name'], product_summary['profit'], color=colors)
        ax1.set_xlabel('Total Profit ($)')
        ax1.set_title('Product Profitability')
        ax1.axvline(x=0, color='black', linestyle='-', linewidth=0.5)
        ax1.grid(axis='x', alpha=0.3)
        
        # 2. Revenue vs Cost by Product
        ax2 = plt.subplot(2, 3, 2)
        product_finance = self.data.groupby('product_name').agg({
            'revenue': 'sum',
            'total_cost': 'sum'
        }).reset_index()
        
        x = range(len(product_finance))
        width = 0.35
        ax2.bar([i - width/2 for i in x], product_finance['revenue'], width, label='Revenue', color='blue', alpha=0.7)
        ax2.bar([i + width/2 for i in x], product_finance['total_cost'], width, label='Cost', color='red', alpha=0.7)
        ax2.set_xlabel('Product')
        ax2.set_ylabel('Amount ($)')
        ax2.set_title('Revenue vs Cost by Product')
        ax2.set_xticks(x)
        ax2.set_xticklabels(product_finance['product_name'], rotation=45, ha='right')
        ax2.legend()
        ax2.grid(axis='y', alpha=0.3)
        
        # 3. Monthly Revenue Trend
        ax3 = plt.subplot(2, 3, 3)
        monthly = self.data.groupby('month').agg({
            'revenue': 'sum',
            'profit': 'sum'
        }).reset_index()
        
        ax3.plot(monthly['month'], monthly['revenue'], marker='o', label='Revenue', linewidth=2)
        ax3.plot(monthly['month'], monthly['profit'], marker='s', label='Profit', linewidth=2)
        ax3.set_xlabel('Month')
        ax3.set_ylabel('Amount ($)')
        ax3.set_title('Monthly Revenue & Profit Trend')
        ax3.legend()
        ax3.grid(True, alpha=0.3)
        ax3.tick_params(axis='x', rotation=45)
        
        # 4. Profit Margin by Product
        ax4 = plt.subplot(2, 3, 4)
        product_margin = self.data.groupby('product_name').agg({
            'revenue': 'sum',
            'profit': 'sum'
        }).reset_index()
        product_margin['margin'] = (product_margin['profit'] / product_margin['revenue'] * 100).fillna(0)
        product_margin = product_margin.sort_values('margin', ascending=False)
        
        colors = ['green' if m > 0 else 'red' for m in product_margin['margin']]
        ax4.barh(product_margin['product_name'], product_margin['margin'], color=colors)
        ax4.set_xlabel('Profit Margin (%)')
        ax4.set_title('Profit Margin by Product')
        ax4.axvline(x=0, color='black', linestyle='-', linewidth=0.5)
        ax4.axvline(x=Config.TARGET_PROFIT_MARGIN, color='orange', linestyle='--', linewidth=1, label=f'Target ({Config.TARGET_PROFIT_MARGIN}%)')
        ax4.legend()
        ax4.grid(axis='x', alpha=0.3)
        
        # 5. Sales Volume by Product
        ax5 = plt.subplot(2, 3, 5)
        volume = self.data.groupby('product_name')['units_sold'].sum().sort_values(ascending=False)
        ax5.bar(volume.index, volume.values, color='steelblue', alpha=0.7)
        ax5.set_xlabel('Product')
        ax5.set_ylabel('Units Sold')
        ax5.set_title('Sales Volume by Product')
        ax5.tick_params(axis='x', rotation=45)
        ax5.grid(axis='y', alpha=0.3)
        
        # 6. Overall Financial Summary (Pie Chart)
        ax6 = plt.subplot(2, 3, 6)
        metrics = self.analysis_results['overall_metrics']
        financial_data = [metrics['total_profit'], metrics['total_cost']]
        labels = [f"Net Profit\n${metrics['total_profit']:,.0f}", f"Total Cost\n${metrics['total_cost']:,.0f}"]
        colors_pie = ['green' if metrics['total_profit'] > 0 else 'red', 'lightcoral']
        ax6.pie(financial_data, labels=labels, colors=colors_pie, autopct='%1.1f%%', startangle=90)
        ax6.set_title(f"Financial Distribution\nTotal Revenue: ${metrics['total_revenue']:,.0f}")
        
        plt.tight_layout()
        
        # Save chart
        chart_path = os.path.join(Config.OUTPUT_DIR, 'business_analysis_charts.png')
        plt.savefig(chart_path, dpi=Config.CHART_DPI, bbox_inches='tight')
        plt.close()
        
        print(f"   ✓ Charts saved to: {chart_path}")
        
        # Add to report
        self.report_content.append(f"""
VISUALIZATIONS
{'-'*80}

Charts have been generated and saved to: {chart_path}

The visualizations include:
  1. Product Profitability Analysis
  2. Revenue vs Cost Comparison
  3. Monthly Revenue & Profit Trends
  4. Profit Margin by Product
  5. Sales Volume Distribution
  6. Overall Financial Distribution

""")
        
    def save_report(self) -> str:
        """
        Save complete report to file
        Returns: Path to saved report
        """
        # Generate footer
        footer = f"""
{'='*80}
                            END OF REPORT
{'='*80}

Report generated by Autonomous Business Analyst AI
For questions or clarifications, please consult your business analyst team.

"""
        self.report_content.append(footer)
        
        # Combine all sections
        full_report = ''.join(self.report_content)
        
        # Save to file
        report_path = os.path.join(Config.OUTPUT_DIR, 'business_analysis_report.txt')
        with open(report_path, 'w', encoding="utf-8") as f:
            f.write(full_report)
        
        print(f"\n✅ Report saved to: {report_path}")
        return report_path
        
    def generate_full_report(self) -> str:
        """
        Generate complete business report
        Returns: Path to generated report
        """
        print("\n" + "="*60)
        print("🤖 REPORT GENERATOR ACTIVATED")
        print("="*60)
        
        self.generate_header()
        self.generate_executive_summary()
        self.generate_detailed_analysis()
        self.generate_recommendations_section()
        self.generate_target_profit_plan()
        self.generate_action_plan()
        self.generate_validation_summary()
        self.create_visualizations()
        
        report_path = self.save_report()
        
        print("\n✅ Report Generation: Complete!")
        return report_path
