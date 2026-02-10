"""
Decision Intelligence Module
Compares strategies and selects optimal recommendations
"""

from typing import Dict, List


class DecisionIntelligence:
    """
    Makes intelligent decisions by comparing multiple strategies
    Ranks and selects optimal business actions
    """
    
    def __init__(self, recommendations: Dict, validation_results: Dict):
        self.recommendations = recommendations
        self.validation_results = validation_results
        self.decisions = {}
        
    def score_pricing_strategies(self) -> List[Dict]:
        """
        Score and rank pricing strategies
        Returns: Ranked list of pricing strategies
        """
        print("\n🎯 Decision Intelligence: Scoring pricing strategies...")
        
        approved_pricing = self.validation_results.get('pricing_approved', [])
        
        scored_strategies = []
        for rec in approved_pricing:
            score = 0
            reasoning = []
            
            # Factor 1: Impact on profitability (0-40 points)
            if rec['action'] == 'INCREASE_PRICE' and rec.get('current_profit_margin', 0) < 0:
                score += 40
                reasoning.append('Turns loss-making product profitable (+40)')
            elif rec['action'] == 'OPTIMIZE_PRICE':
                score += 30
                reasoning.append('Improves margins significantly (+30)')
            elif rec['action'] == 'MAINTAIN':
                score += 20
                reasoning.append('Maintains healthy status (+20)')
            
            # Factor 2: Feasibility (0-30 points)
            price_change_pct = abs(rec.get('price_change_pct', 0))
            if price_change_pct < 10:
                score += 30
                reasoning.append('Minimal price change - low risk (+30)')
            elif price_change_pct < 25:
                score += 20
                reasoning.append('Moderate price change - manageable (+20)')
            else:
                score += 10
                reasoning.append('Significant price change - higher risk (+10)')
            
            # Factor 3: Market positioning (0-30 points)
            if rec.get('current_profit_margin', 0) > 30:
                score += 30
                reasoning.append('Strong market position (+30)')
            elif rec.get('current_profit_margin', 0) > 15:
                score += 20
                reasoning.append('Stable market position (+20)')
            else:
                score += 10
                reasoning.append('Needs strengthening (+10)')
            
            scored_strategies.append({
                **rec,
                'strategy_score': score,
                'score_reasoning': reasoning,
                'priority': 'HIGH' if score >= 70 else 'MEDIUM' if score >= 50 else 'LOW'
            })
        
        # Sort by score
        scored_strategies.sort(key=lambda x: x['strategy_score'], reverse=True)
        
        for strategy in scored_strategies[:3]:
            print(f"   ✓ {strategy['product_name']}: Score {strategy['strategy_score']} - {strategy['priority']} priority")
        
        self.decisions['pricing_ranked'] = scored_strategies
        return scored_strategies
    
    def select_optimal_sales_strategies(self) -> List[Dict]:
        """
        Select best sales strategies based on ROI potential
        Returns: Optimal sales strategies
        """
        print("\n🎯 Decision Intelligence: Selecting optimal sales strategies...")
        
        approved_sales = self.validation_results.get('sales_approved', [])
        
        optimal_strategies = []
        for strategy in approved_sales:
            roi_score = 0
            selection_reasoning = []
            
            # Evaluate investment efficiency
            investment = strategy.get('investment_required', 'Unknown')
            target_growth = strategy.get('target_growth', '0')
            
            if investment == 'Low':
                roi_score += 40
                selection_reasoning.append('Low investment requirement (+40)')
            elif investment == 'Medium':
                roi_score += 25
                selection_reasoning.append('Medium investment requirement (+25)')
            elif investment == 'High':
                roi_score += 10
                selection_reasoning.append('High investment requirement (+10)')
            
            # Evaluate growth potential
            if 'EXPAND' in strategy.get('strategy', ''):
                roi_score += 35
                selection_reasoning.append('High growth potential (+35)')
            elif 'BOOST' in strategy.get('strategy', ''):
                roi_score += 30
                selection_reasoning.append('Good growth opportunity (+30)')
            elif 'OPTIMIZE' in strategy.get('strategy', ''):
                roi_score += 25
                selection_reasoning.append('Steady improvement potential (+25)')
            
            # Timeline consideration
            timeline = strategy.get('timeline', '')
            if '3-6' in timeline:
                roi_score += 25
                selection_reasoning.append('Quick results expected (+25)')
            elif '6-12' in timeline:
                roi_score += 15
                selection_reasoning.append('Medium-term results (+15)')
            
            optimal_strategies.append({
                **strategy,
                'roi_score': roi_score,
                'selection_reasoning': selection_reasoning,
                'recommendation': 'EXECUTE' if roi_score >= 60 else 'CONSIDER' if roi_score >= 40 else 'POSTPONE'
            })
        
        # Sort by ROI score
        optimal_strategies.sort(key=lambda x: x['roi_score'], reverse=True)
        
        for strategy in optimal_strategies[:3]:
            print(f"   ✓ {strategy['product_name']}: ROI Score {strategy['roi_score']} - {strategy['recommendation']}")
        
        self.decisions['sales_optimal'] = optimal_strategies
        return optimal_strategies
    
    def prioritize_cost_reductions(self) -> List[Dict]:
        """
        Prioritize cost reduction initiatives
        Returns: Prioritized cost reduction list
        """
        print("\n🎯 Decision Intelligence: Prioritizing cost reductions...")
        
        approved_costs = self.validation_results.get('cost_approved', [])
        
        prioritized = []
        for cost_rec in approved_costs:
            priority_score = 0
            priority_reasoning = []
            
            # Factor 1: Savings impact (0-50 points)
            annual_impact = cost_rec.get('annual_impact', 0)
            if annual_impact > 10000:
                priority_score += 50
                priority_reasoning.append('High annual savings impact (+50)')
            elif annual_impact > 5000:
                priority_score += 35
                priority_reasoning.append('Moderate annual savings (+35)')
            else:
                priority_score += 20
                priority_reasoning.append('Low annual savings (+20)')
            
            # Factor 2: Implementation ease (0-30 points)
            num_opportunities = len(cost_rec.get('opportunities', []))
            if num_opportunities <= 2:
                priority_score += 30
                priority_reasoning.append('Few focused initiatives - easier to implement (+30)')
            else:
                priority_score += 15
                priority_reasoning.append('Multiple initiatives - complex implementation (+15)')
            
            # Factor 3: Risk level (0-20 points)
            savings_pct = cost_rec.get('potential_savings_pct', 0)
            if savings_pct < 15:
                priority_score += 20
                priority_reasoning.append('Low risk - moderate reduction (+20)')
            else:
                priority_score += 10
                priority_reasoning.append('Moderate risk - significant reduction (+10)')
            
            prioritized.append({
                **cost_rec,
                'priority_score': priority_score,
                'priority_reasoning': priority_reasoning,
                'execution_priority': 'IMMEDIATE' if priority_score >= 70 else 'SOON' if priority_score >= 50 else 'LATER'
            })
        
        # Sort by priority score
        prioritized.sort(key=lambda x: x['priority_score'], reverse=True)
        
        for item in prioritized[:3]:
            print(f"   ✓ {item['product_name']}: Priority {item['priority_score']} - {item['execution_priority']}")
        
        self.decisions['cost_prioritized'] = prioritized
        return prioritized
    
    def select_profit_target_scenario(self) -> Dict:
        """
        Select best scenario to achieve target profit
        Returns: Recommended scenario with execution plan
        """
        print("\n🎯 Decision Intelligence: Selecting profit achievement scenario...")
        
        plan = self.recommendations.get('target_profit_plan', {})
        scenarios = plan.get('scenarios', [])
        
        best_scenario = None
        best_score = 0
        
        for scenario in scenarios:
            score = 0
            reasoning = []
            
            # Evaluate feasibility
            feasibility = scenario.get('feasibility', 'Unknown')
            if feasibility == 'High':
                score += 50
                reasoning.append('High feasibility (+50)')
            elif feasibility == 'Medium':
                score += 30
                reasoning.append('Medium feasibility (+30)')
            else:
                score += 10
                reasoning.append('Low feasibility (+10)')
            
            # Evaluate timeline
            timeline = scenario.get('timeline', '')
            if '3-6' in timeline:
                score += 30
                reasoning.append('Quick implementation (+30)')
            elif '6-9' in timeline:
                score += 25
                reasoning.append('Reasonable timeline (+25)')
            else:
                score += 15
                reasoning.append('Long timeline (+15)')
            
            # Evaluate risk
            if 'Balanced' in scenario.get('name', ''):
                score += 20
                reasoning.append('Balanced risk profile (+20)')
            
            scenario['selection_score'] = score
            scenario['selection_reasoning'] = reasoning
            
            if score > best_score:
                best_score = score
                best_scenario = scenario
        
        if best_scenario:
            print(f"   ✓ Selected: {best_scenario['name']}")
            print(f"   ✓ Score: {best_score}")
            print(f"   ✓ Feasibility: {best_scenario['feasibility']}")
        
        self.decisions['selected_scenario'] = best_scenario
        return best_scenario
    
    def generate_action_plan(self) -> Dict:
        """
        Generate comprehensive action plan
        Returns: Prioritized action plan with timeline
        """
        print("\n🎯 Decision Intelligence: Generating action plan...")
        
        action_plan = {
            'immediate_actions': [],
            'short_term_actions': [],
            'medium_term_actions': [],
            'long_term_actions': []
        }
        
        # Immediate: High-priority pricing and cost reductions
        pricing_ranked = self.decisions.get('pricing_ranked', [])
        for rec in pricing_ranked[:2]:
            if rec.get('priority') == 'HIGH':
                action_plan['immediate_actions'].append({
                    'action': f"Adjust price for {rec['product_name']}",
                    'type': 'Pricing',
                    'details': rec['rationale'],
                    'timeline': '1-2 weeks'
                })
        
        # Short-term: Quick-win cost reductions
        cost_prioritized = self.decisions.get('cost_prioritized', [])
        for rec in cost_prioritized[:2]:
            if rec.get('execution_priority') == 'IMMEDIATE':
                action_plan['short_term_actions'].append({
                    'action': f"Reduce costs for {rec['product_name']}",
                    'type': 'Cost Reduction',
                    'details': f"Target ${rec['total_potential_savings']:.2f} savings per unit",
                    'timeline': '1-3 months'
                })
        
        # Medium-term: Sales strategies
        sales_optimal = self.decisions.get('sales_optimal', [])
        for strategy in sales_optimal[:3]:
            if strategy.get('recommendation') in ['EXECUTE', 'CONSIDER']:
                action_plan['medium_term_actions'].append({
                    'action': f"{strategy['strategy']} for {strategy['product_name']}",
                    'type': 'Sales Growth',
                    'details': ', '.join(strategy['actions'][:2]),
                    'timeline': strategy.get('timeline', '3-6 months')
                })
        
        # Long-term: Target profit scenario
        selected_scenario = self.decisions.get('selected_scenario', {})
        if selected_scenario:
            action_plan['long_term_actions'].append({
                'action': f"Execute {selected_scenario['name']} strategy",
                'type': 'Strategic',
                'details': selected_scenario['approach'],
                'timeline': selected_scenario.get('timeline', '6-12 months')
            })
        
        print(f"   ✓ Immediate actions: {len(action_plan['immediate_actions'])}")
        print(f"   ✓ Short-term actions: {len(action_plan['short_term_actions'])}")
        print(f"   ✓ Medium-term actions: {len(action_plan['medium_term_actions'])}")
        print(f"   ✓ Long-term actions: {len(action_plan['long_term_actions'])}")
        
        self.decisions['action_plan'] = action_plan
        return action_plan
    
    def run_full_decision_making(self) -> Dict:
        """
        Execute complete decision-making pipeline
        Returns: All decisions and action plan
        """
        print("\n" + "="*60)
        print("🤖 DECISION INTELLIGENCE ACTIVATED")
        print("="*60)
        
        self.score_pricing_strategies()
        self.select_optimal_sales_strategies()
        self.prioritize_cost_reductions()
        self.select_profit_target_scenario()
        self.generate_action_plan()
        
        print("\n✅ Decision Intelligence: Decision-making complete!")
        return self.decisions
    
    def get_decisions(self) -> Dict:
        """Return all decisions"""
        return self.decisions
