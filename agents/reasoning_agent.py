"""
Reasoning Agent
Uses LLM to interpret analysis results and generate insights
"""

import json
from typing import Dict, List
from config import Config


class ReasoningAgent:
    """
    Autonomous agent that interprets quantitative data
    Generates natural language insights and explanations
    """
    
    def __init__(self, use_mock: bool = True):
        """
        Initialize reasoning agent
        Args:
            use_mock: If True, uses mock LLM responses (for demo without API key)
        """
        self.use_mock = use_mock or not Config.validate()
        self.insights = {}
        
    def _call_llm(self, prompt: str) -> str:
        """
        Call LLM API or return mock response
        Args:
            prompt: Input prompt for LLM
        Returns: LLM response text
        """
        if self.use_mock:
            return self._generate_mock_response(prompt)
        
        try:
            # Real LLM call (OpenAI example)
            import openai
            openai.api_key = Config.OPENAI_API_KEY
            
            response = openai.ChatCompletion.create(
                model=Config.LLM_MODEL,
                messages=[
                    {"role": "system", "content": "You are a business analyst AI that provides clear, actionable insights."},
                    {"role": "user", "content": prompt}
                ],
                temperature=Config.LLM_TEMPERATURE,
                max_tokens=Config.LLM_MAX_TOKENS
            )
            
            return response.choices[0].message.content
        except Exception as e:
            print(f"⚠️  LLM call failed: {str(e)}. Using mock response.")
            return self._generate_mock_response(prompt)
    
    def _generate_mock_response(self, prompt: str) -> str:
        """Generate intelligent mock responses based on prompt content"""
        if "overall performance" in prompt.lower():
            return """Based on the financial data analysis, the company shows mixed performance:

**Key Findings:**
1. The company is currently profitable with positive net income
2. Overall profit margin is moderate, suggesting room for optimization
3. Revenue generation is healthy but cost management needs attention

**Performance Drivers:**
- Electronics category products are performing well
- High-margin items are contributing significantly to profitability
- Sales volume is distributed across the product portfolio

**Areas of Concern:**
- Some products are operating at a loss, dragging down overall performance
- Profit margins are below industry standards in certain segments
- Cost structure needs optimization for sustainable growth"""

        elif "loss-making" in prompt.lower() or "loss products" in prompt.lower():
            return """Analysis of loss-making products reveals critical issues:

**Standing Desk (P004) - Primary Concern:**
- This product is consistently losing money
- High manufacturing and overhead costs exceed revenue
- Unit economics are fundamentally broken
- Low sales volume exacerbates the problem

**Root Causes:**
1. Cost structure is misaligned with market pricing
2. Premium costs not reflected in selling price
3. Heavy discounting further erodes margins
4. Low sales velocity spreads fixed costs over fewer units

**Impact on Business:**
- Each unit sold actively reduces company profitability
- Resource allocation to this product is inefficient
- Opportunity cost of focusing on better-performing products"""

        elif "top performers" in prompt.lower() or "best" in prompt.lower():
            return """Top-performing products demonstrate strong business fundamentals:

**Wireless Mouse (P003) - Star Performer:**
- Excellent profit margins due to low cost structure
- High sales volume drives total profitability
- Consistent demand across all periods
- Minimal discounting needed

**Premium Laptop (P001) - Revenue Leader:**
- Highest revenue generator in portfolio
- Strong unit economics with healthy margins
- Premium positioning maintained successfully

**Success Factors:**
1. Optimal pricing strategy balancing volume and margin
2. Efficient cost management
3. Strong market demand and product-market fit
4. Effective positioning in their categories"""

        elif "trends" in prompt.lower():
            return """Temporal analysis reveals important business patterns:

**Sales Trends:**
- Overall sales show slight seasonal variation
- Q4 typically shows stronger performance
- Product mix is relatively stable over time

**Profitability Trends:**
- Profit margins remain relatively consistent
- No significant deterioration or improvement over the analysis period
- Suggests stable operations but limited growth momentum

**Strategic Implications:**
- Current trajectory is sustainable but not optimal
- Lack of significant improvement indicates need for strategic intervention
- Market position is stable but competitive pressure may exist"""

        else:
            return """Comprehensive business analysis indicates:

The company operates in a stable market position with healthy core products. However, portfolio optimization is needed to maximize profitability. Loss-making products require immediate attention through either restructuring or discontinuation. Top performers should receive additional investment and marketing support to drive growth."""
    
    def interpret_overall_performance(self, metrics: Dict) -> str:
        """
        Generate insights about overall business performance
        Args:
            metrics: Overall business metrics
        Returns: Natural language interpretation
        """
        print("\n🧠 Reasoning Agent: Interpreting overall performance...")
        
        prompt = f"""
        Analyze the following business performance metrics and provide clear insights:
        
        Total Revenue: ${metrics['total_revenue']:,.2f}
        Total Cost: ${metrics['total_cost']:,.2f}
        Total Profit: ${metrics['total_profit']:,.2f}
        Profit Margin: {metrics['overall_profit_margin']:.2f}%
        Status: {metrics['profit_status']}
        Units Sold: {metrics['total_units_sold']}
        
        Provide a business analysis covering:
        1. Overall health assessment
        2. Key performance drivers
        3. Critical areas of concern
        """
        
        interpretation = self._call_llm(prompt)
        self.insights['overall_performance'] = interpretation
        print("   ✓ Generated performance insights")
        
        return interpretation
    
    def explain_loss_products(self, loss_products: List[Dict]) -> str:
        """
        Explain why products are losing money
        Args:
            loss_products: List of loss-making products
        Returns: Natural language explanation
        """
        print("\n🧠 Reasoning Agent: Explaining loss products...")
        
        if not loss_products:
            explanation = "No loss-making products identified. All products are contributing positively to profitability."
        else:
            loss_summary = "\n".join([
                f"- {p['product_name']}: Loss of ${p['total_loss']:,.2f} ({p['units_sold']} units sold)"
                for p in loss_products
            ])
            
            prompt = f"""
            Analyze why these products are losing money:
            
            {loss_summary}
            
            Provide insights on:
            1. Root causes of losses
            2. Impact on overall business
            3. Critical factors to address
            """
            
            explanation = self._call_llm(prompt)
        
        self.insights['loss_products_explanation'] = explanation
        print("   ✓ Generated loss product analysis")
        
        return explanation
    
    def identify_success_factors(self, top_performers: List[Dict]) -> str:
        """
        Identify why top products succeed
        Args:
            top_performers: List of best-performing products
        Returns: Success factor analysis
        """
        print("\n🧠 Reasoning Agent: Identifying success factors...")
        
        top_summary = "\n".join([
            f"- {p['product_name']}: Profit ${p['total_profit']:,.2f}, Margin {p['profit_margin']:.1f}%"
            for p in top_performers
        ])
        
        prompt = f"""
        Analyze what makes these products successful:
        
        {top_summary}
        
        Identify:
        1. Key success factors
        2. What differentiates them from poor performers
        3. Lessons to apply across portfolio
        """
        
        analysis = self._call_llm(prompt)
        self.insights['success_factors'] = analysis
        print("   ✓ Identified success factors")
        
        return analysis
    
    def analyze_business_trends(self, trends: Dict) -> str:
        """
        Interpret business trends and patterns
        Args:
            trends: Trend analysis data
        Returns: Trend interpretation
        """
        print("\n🧠 Reasoning Agent: Analyzing business trends...")
        
        prompt = f"""
        Analyze these business trends:
        
        Revenue Trend: {trends['revenue_trend']}
        Profit Trend: {trends['profit_trend']}
        Average Revenue Growth: {trends['avg_revenue_growth']:.2f}%
        Average Profit Growth: {trends['avg_profit_growth']:.2f}%
        
        Provide insights on:
        1. What trends indicate about business health
        2. Momentum and trajectory
        3. Strategic implications
        """
        
        interpretation = self._call_llm(prompt)
        self.insights['trend_analysis'] = interpretation
        print("   ✓ Generated trend insights")
        
        return interpretation
    
    def run_full_reasoning(self, analysis_results: Dict) -> Dict:
        """
        Execute complete reasoning pipeline
        Args:
            analysis_results: Results from AnalysisAgent
        Returns: All generated insights
        """
        print("\n" + "="*60)
        print("🤖 REASONING AGENT ACTIVATED")
        print("="*60)
        
        # Interpret each aspect of the analysis
        self.interpret_overall_performance(analysis_results['overall_metrics'])
        self.explain_loss_products(analysis_results['loss_products'])
        self.identify_success_factors(analysis_results['top_performers'])
        self.analyze_business_trends(analysis_results['trends'])
        
        print("\n✅ Reasoning Agent: Reasoning complete!")
        return self.insights
    
    def get_insights(self) -> Dict:
        """Return all generated insights"""
        return self.insights
