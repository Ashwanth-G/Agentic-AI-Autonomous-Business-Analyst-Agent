"""
Validation Agent
Validates recommendations for feasibility and realism
"""

from typing import Dict, List, Tuple


class ValidationAgent:
    """
    Autonomous agent that validates recommendations
    Ensures strategies are realistic and achievable
    """
    
    def __init__(self, recommendations: Dict, analysis_results: Dict):
        self.recommendations = recommendations
        self.analysis_results = analysis_results
        self.validation_results = {}
        
    def validate_pricing_recommendations(self) -> Tuple[List[Dict], List[Dict]]:
        """
        Validate pricing recommendations
        Returns: (approved_recommendations, rejected_recommendations)
        """
        print("\n✅ Validation Agent: Validating pricing recommendations...")
        
        approved = []
        rejected = []
        
        for rec in self.recommendations.get('pricing', []):
            is_valid = True
            rejection_reasons = []
            
            # Rule 1: Price increase should not exceed 50%
            if rec.get('price_change_pct', 0) > 50:
                is_valid = False
                rejection_reasons.append('Price increase >50% may cause customer loss')
            
            # Rule 2: Price should not go below cost
            if rec.get('recommended_price', 0) < rec.get('avg_cost_per_unit', 0):
                is_valid = False
                rejection_reasons.append('Price below cost is unsustainable')
            
            # Rule 3: Price reduction for already loss-making products
            if rec.get('action') == 'REDUCE_PRICE' and rec.get('current_profit_margin', 0) < 0:
                is_valid = False
                rejection_reasons.append('Cannot reduce price on loss-making product')
            
            if is_valid:
                approved.append({**rec, 'validation_status': 'APPROVED'})
                print(f"   ✓ Approved: {rec['product_name']} - {rec['action']}")
            else:
                rejected.append({
                    **rec,
                    'validation_status': 'REJECTED',
                    'rejection_reasons': rejection_reasons
                })
                print(f"   ✗ Rejected: {rec['product_name']} - {', '.join(rejection_reasons)}")
        
        self.validation_results['pricing_approved'] = approved
        self.validation_results['pricing_rejected'] = rejected
        
        return approved, rejected
    
    def validate_sales_strategies(self) -> Tuple[List[Dict], List[Dict]]:
        """
        Validate sales growth strategies
        Returns: (approved_strategies, rejected_strategies)
        """
        print("\n✅ Validation Agent: Validating sales strategies...")
        
        approved = []
        rejected = []
        
        for strategy in self.recommendations.get('sales_strategies', []):
            is_valid = True
            rejection_reasons = []
            
            # Rule 1: Don't invest heavily in loss-making products
            if strategy.get('investment_required') == 'High' and 'RESTRUCTURE' in strategy.get('strategy', ''):
                is_valid = False
                rejection_reasons.append('High investment in loss-making product is risky')
            
            # Rule 2: Growth targets should be realistic
            target_growth = strategy.get('target_growth', '0%')
            if 'N/A' not in target_growth:
                # Extract percentage if present
                try:
                    max_growth = int(''.join(filter(str.isdigit, target_growth.split('-')[-1])))
                    if max_growth > 100:
                        is_valid = False
                        rejection_reasons.append('Growth target >100% is unrealistic')
                except:
                    pass
            
            if is_valid:
                approved.append({**strategy, 'validation_status': 'APPROVED'})
                print(f"   ✓ Approved: {strategy['product_name']} - {strategy['strategy']}")
            else:
                rejected.append({
                    **strategy,
                    'validation_status': 'REJECTED',
                    'rejection_reasons': rejection_reasons
                })
                print(f"   ✗ Rejected: {strategy['product_name']} - {', '.join(rejection_reasons)}")
        
        self.validation_results['sales_approved'] = approved
        self.validation_results['sales_rejected'] = rejected
        
        return approved, rejected
    
    def validate_cost_reductions(self) -> Tuple[List[Dict], List[Dict]]:
        """
        Validate cost reduction recommendations
        Returns: (approved_reductions, rejected_reductions)
        """
        print("\n✅ Validation Agent: Validating cost reduction plans...")
        
        approved = []
        rejected = []
        
        for cost_rec in self.recommendations.get('cost_reduction', []):
            is_valid = True
            rejection_reasons = []
            
            # Rule 1: Total cost reduction should not exceed 30%
            if cost_rec.get('potential_savings_pct', 0) > 30:
                is_valid = False
                rejection_reasons.append('Cost reduction >30% may compromise quality')
            
            # Rule 2: Validate individual opportunities
            for opp in cost_rec.get('opportunities', []):
                saving_pct = (opp['saving_potential'] / opp['current_cost'] * 100) if opp['current_cost'] > 0 else 0
                if saving_pct > 50:
                    is_valid = False
                    rejection_reasons.append(f"{opp['category']} reduction of {saving_pct:.0f}% is too aggressive")
            
            if is_valid:
                approved.append({**cost_rec, 'validation_status': 'APPROVED'})
                print(f"   ✓ Approved: {cost_rec['product_name']} - ${cost_rec['total_potential_savings']:.2f} savings")
            else:
                rejected.append({
                    **cost_rec,
                    'validation_status': 'REJECTED',
                    'rejection_reasons': rejection_reasons
                })
                print(f"   ✗ Rejected: {cost_rec['product_name']} - {', '.join(rejection_reasons)}")
        
        self.validation_results['cost_approved'] = approved
        self.validation_results['cost_rejected'] = rejected
        
        return approved, rejected
    
    def validate_target_profit_plan(self) -> Dict:
        """
        Validate the target profit achievement plan
        Returns: Validation result with feasibility assessment
        """
        print("\n✅ Validation Agent: Validating target profit plan...")
        
        plan = self.recommendations.get('target_profit_plan', {})
        
        validation = {
            'plan_valid': True,
            'feasibility_assessment': {},
            'warnings': [],
            'recommended_adjustments': []
        }
        
        # Assess profit gap
        gap_pct = plan.get('gap_percentage', 0)
        
        if gap_pct > 50:
            validation['warnings'].append('Profit gap exceeds 50% of current revenue - highly challenging')
            validation['recommended_adjustments'].append('Consider multi-year timeline')
        elif gap_pct > 30:
            validation['warnings'].append('Significant profit gap - requires substantial changes')
        
        # Validate scenarios
        for scenario in plan.get('scenarios', []):
            feasibility = scenario.get('feasibility', 'Unknown')
            scenario_name = scenario.get('name')
            
            if feasibility == 'Low':
                validation['warnings'].append(f'{scenario_name} has low feasibility')
            
            validation['feasibility_assessment'][scenario_name] = {
                'feasibility': feasibility,
                'approved': feasibility in ['High', 'Medium']
            }
        
        # Overall assessment
        if len(validation['warnings']) > 2:
            validation['plan_valid'] = False
            validation['recommended_adjustments'].append('Revise target margin to more achievable level')
        
        print(f"   ✓ Plan validation: {'APPROVED' if validation['plan_valid'] else 'NEEDS REVISION'}")
        if validation['warnings']:
            print(f"   ⚠️  {len(validation['warnings'])} warnings identified")
        
        self.validation_results['target_profit_plan'] = validation
        
        return validation
    
    def generate_validation_summary(self) -> Dict:
        """
        Generate overall validation summary
        Returns: Summary of all validations
        """
        print("\n✅ Validation Agent: Generating summary...")
        
        summary = {
            'total_recommendations': 0,
            'total_approved': 0,
            'total_rejected': 0,
            'approval_rate': 0,
            'critical_issues': [],
            'green_light_strategies': []
        }
        
        # Count approvals and rejections
        for category in ['pricing', 'sales', 'cost']:
            approved_key = f'{category}_approved'
            rejected_key = f'{category}_rejected'
            
            approved = len(self.validation_results.get(approved_key, []))
            rejected = len(self.validation_results.get(rejected_key, []))
            
            summary['total_approved'] += approved
            summary['total_rejected'] += rejected
        
        summary['total_recommendations'] = summary['total_approved'] + summary['total_rejected']
        
        if summary['total_recommendations'] > 0:
            summary['approval_rate'] = (summary['total_approved'] / summary['total_recommendations'] * 100)
        
        # Identify green light strategies (all validations passed)
        if summary['total_rejected'] == 0 and summary['total_approved'] > 0:
            summary['green_light_strategies'].append('All recommendations approved for execution')
        
        # Identify critical issues
        if summary['approval_rate'] < 50:
            summary['critical_issues'].append('Low approval rate - recommendations need significant revision')
        
        print(f"   ✓ Approval rate: {summary['approval_rate']:.1f}%")
        print(f"   ✓ {summary['total_approved']} approved, {summary['total_rejected']} rejected")
        
        self.validation_results['summary'] = summary
        
        return summary
    
    def run_full_validation(self) -> Dict:
        """
        Execute complete validation pipeline
        Returns: All validation results
        """
        print("\n" + "="*60)
        print("🤖 VALIDATION AGENT ACTIVATED")
        print("="*60)
        
        self.validate_pricing_recommendations()
        self.validate_sales_strategies()
        self.validate_cost_reductions()
        self.validate_target_profit_plan()
        self.generate_validation_summary()
        
        print("\n✅ Validation Agent: Validation complete!")
        return self.validation_results
    
    def get_validation_results(self) -> Dict:
        """Return validation results"""
        return self.validation_results
