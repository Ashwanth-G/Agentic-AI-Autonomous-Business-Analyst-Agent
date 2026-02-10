"""
Main Orchestrator
Coordinates all agents and modules for autonomous business analysis
"""

import sys
from datetime import datetime
from config import Config
from modules.data_processing import DataProcessor
from agents.analysis_agent import AnalysisAgent
from agents.reasoning_agent import ReasoningAgent
from agents.recommendation_agent import RecommendationAgent
from agents.validation_agent import ValidationAgent
from modules.decision_intelligence import DecisionIntelligence
from modules.reporting import ReportGenerator


class AutonomousBusinessAnalyst:
    """
    Main orchestrator for the autonomous business analyst system
    Coordinates all agents and modules in proper sequence
    """
    
    def __init__(self):
        self.start_time = None
        self.data_processor = None
        self.processed_data = None
        self.analysis_agent = None
        self.reasoning_agent = None
        self.recommendation_agent = None
        self.validation_agent = None
        self.decision_intelligence = None
        self.report_generator = None
        
        # Results storage
        self.analysis_results = None
        self.reasoning_insights = None
        self.recommendations = None
        self.validation_results = None
        self.decisions = None
        self.report_path = None
        
    def print_banner(self):
        """Print system banner"""
        banner = """
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║              🤖 AUTONOMOUS BUSINESS ANALYST AI SYSTEM 🤖                  ║
║                                                                           ║
║                  Multi-Agent Architecture for Business Intelligence       ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝

🎯 Mission: Analyze business data, identify insights, and generate strategies
📊 Data-Driven | 🧠 AI-Powered | ⚡ Fully Automated

"""
        print(banner)
        
    def initialize_system(self) -> bool:
        """
        Initialize all system components
        Returns: True if successful, False otherwise
        """
        print("🚀 Initializing Autonomous Business Analyst System...")
        print(f"⏰ Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"📁 Working Directory: {Config.DATA_DIR}")
        print(f"📤 Output Directory: {Config.OUTPUT_DIR}")
        print(f"🎯 Target Profit Margin: {Config.TARGET_PROFIT_MARGIN}%")
        
        # Validate configuration
        Config.validate()
        
        # Create output directory
        Config.create_output_dir()
        
        print("\n✅ System initialized successfully!\n")
        return True
        
    def execute_data_pipeline(self) -> bool:
        """
        Execute data processing pipeline
        Returns: True if successful, False otherwise
        """
        print("\n" + "="*80)
        print("PHASE 1: DATA PROCESSING")
        print("="*80)
        
        self.data_processor = DataProcessor()
        success, self.processed_data = self.data_processor.process_all()
        
        if not success:
            print("\n❌ Data processing failed!")
            return False
        
        # Print summary stats
        stats = self.data_processor.get_summary_stats()
        print(f"\n📊 Data Processing Summary:")
        print(f"   • Total Revenue: ${stats['total_revenue']:,.2f}")
        print(f"   • Total Cost: ${stats['total_cost']:,.2f}")
        print(f"   • Total Profit: ${stats['total_profit']:,.2f}")
        print(f"   • Products Analyzed: {stats['num_products']}")
        print(f"   • Time Period: {stats['num_months']} months")
        
        return True
        
    def execute_analysis_agent(self) -> bool:
        """
        Execute analysis agent
        Returns: True if successful, False otherwise
        """
        print("\n" + "="*80)
        print("PHASE 2: QUANTITATIVE ANALYSIS")
        print("="*80)
        
        self.analysis_agent = AnalysisAgent(self.processed_data)
        self.analysis_results = self.analysis_agent.run_full_analysis()
        
        if not self.analysis_results:
            print("\n❌ Analysis failed!")
            return False
        
        return True
        
    def execute_reasoning_agent(self) -> bool:
        """
        Execute reasoning agent
        Returns: True if successful, False otherwise
        """
        print("\n" + "="*80)
        print("PHASE 3: QUALITATIVE REASONING")
        print("="*80)
        
        # Use mock mode by default (can be disabled if API key is provided)
        use_mock = not Config.OPENAI_API_KEY
        self.reasoning_agent = ReasoningAgent(use_mock=use_mock)
        self.reasoning_insights = self.reasoning_agent.run_full_reasoning(self.analysis_results)
        
        if not self.reasoning_insights:
            print("\n❌ Reasoning failed!")
            return False
        
        return True
        
    def execute_recommendation_agent(self) -> bool:
        """
        Execute recommendation agent
        Returns: True if successful, False otherwise
        """
        print("\n" + "="*80)
        print("PHASE 4: STRATEGIC RECOMMENDATIONS")
        print("="*80)
        
        self.recommendation_agent = RecommendationAgent(
            self.processed_data,
            self.analysis_results
        )
        self.recommendations = self.recommendation_agent.run_full_recommendations()
        
        if not self.recommendations:
            print("\n❌ Recommendation generation failed!")
            return False
        
        return True
        
    def execute_validation_agent(self) -> bool:
        """
        Execute validation agent
        Returns: True if successful, False otherwise
        """
        print("\n" + "="*80)
        print("PHASE 5: RECOMMENDATION VALIDATION")
        print("="*80)
        
        self.validation_agent = ValidationAgent(
            self.recommendations,
            self.analysis_results
        )
        self.validation_results = self.validation_agent.run_full_validation()
        
        if not self.validation_results:
            print("\n❌ Validation failed!")
            return False
        
        return True
        
    def execute_decision_intelligence(self) -> bool:
        """
        Execute decision intelligence module
        Returns: True if successful, False otherwise
        """
        print("\n" + "="*80)
        print("PHASE 6: DECISION INTELLIGENCE")
        print("="*80)
        
        self.decision_intelligence = DecisionIntelligence(
            self.recommendations,
            self.validation_results
        )
        self.decisions = self.decision_intelligence.run_full_decision_making()
        
        if not self.decisions:
            print("\n❌ Decision-making failed!")
            return False
        
        return True
        
    def execute_report_generation(self) -> bool:
        """
        Execute report generation
        Returns: True if successful, False otherwise
        """
        print("\n" + "="*80)
        print("PHASE 7: REPORT GENERATION")
        print("="*80)
        
        self.report_generator = ReportGenerator(
            self.processed_data,
            self.analysis_results,
            self.reasoning_insights,
            self.recommendations,
            self.validation_results,
            self.decisions
        )
        
        self.report_path = self.report_generator.generate_full_report()
        
        if not self.report_path:
            print("\n❌ Report generation failed!")
            return False
        
        return True
        
    def print_final_summary(self):
        """Print final execution summary"""
        end_time = datetime.now()
        execution_time = (end_time - self.start_time).total_seconds()
        
        summary = f"""

{'='*80}
                            EXECUTION COMPLETE
{'='*80}

✅ All phases completed successfully!

📊 Analysis Results:
   • Company Status: {self.analysis_results['overall_metrics']['profit_status']}
   • Total Profit: ${self.analysis_results['overall_metrics']['total_profit']:,.2f}
   • Profit Margin: {self.analysis_results['overall_metrics']['overall_profit_margin']:.2f}%
   • Loss-Making Products: {len(self.analysis_results['loss_products'])}

💡 Recommendations Generated:
   • Pricing Strategies: {len(self.recommendations.get('pricing', []))}
   • Sales Strategies: {len(self.recommendations.get('sales_strategies', []))}
   • Cost Reduction Plans: {len(self.recommendations.get('cost_reduction', []))}

✅ Validation Results:
   • Total Recommendations: {self.validation_results['summary']['total_recommendations']}
   • Approved: {self.validation_results['summary']['total_approved']}
   • Approval Rate: {self.validation_results['summary']['approval_rate']:.1f}%

📄 Output Files:
   • Business Report: {self.report_path}
   • Visualizations: {Config.OUTPUT_DIR}/business_analysis_charts.png

⏱️  Execution Time: {execution_time:.2f} seconds

{'='*80}

🎉 Thank you for using Autonomous Business Analyst AI!

Next Steps:
1. Review the generated report at: {self.report_path}
2. Examine the visualizations for data insights
3. Implement the approved recommendations
4. Monitor results and iterate

{'='*80}
"""
        print(summary)
        
    def run(self) -> bool:
        """
        Execute complete autonomous analysis pipeline
        Returns: True if all phases successful, False otherwise
        """
        self.start_time = datetime.now()
        
        # Print banner
        self.print_banner()
        
        # Execute all phases
        phases = [
            ("System Initialization", self.initialize_system),
            ("Data Processing", self.execute_data_pipeline),
            ("Analysis", self.execute_analysis_agent),
            ("Reasoning", self.execute_reasoning_agent),
            ("Recommendations", self.execute_recommendation_agent),
            ("Validation", self.execute_validation_agent),
            ("Decision Intelligence", self.execute_decision_intelligence),
            ("Report Generation", self.execute_report_generation)
        ]
        
        for phase_name, phase_func in phases:
            try:
                if not phase_func():
                    print(f"\n❌ FATAL ERROR: {phase_name} phase failed!")
                    print("❌ Execution aborted.")
                    return False
            except Exception as e:
                print(f"\n❌ EXCEPTION in {phase_name}: {str(e)}")
                import traceback
                traceback.print_exc()
                print("❌ Execution aborted.")
                return False
        
        # Print final summary
        self.print_final_summary()
        
        return True


def main():
    """Main entry point"""
    try:
        # Create and run the autonomous analyst
        analyst = AutonomousBusinessAnalyst()
        success = analyst.run()
        
        # Exit with appropriate code
        sys.exit(0 if success else 1)
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Execution interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ FATAL ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
