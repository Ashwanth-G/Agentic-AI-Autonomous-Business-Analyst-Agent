# 🤖 Autonomous Business Analyst AI

A production-ready, multi-agent AI system that autonomously analyzes business data, identifies profitability insights, and generates strategic recommendations.

## 🎯 Overview

This project implements a sophisticated autonomous business intelligence system using a multi-agent architecture. The system processes sales and cost data, performs comprehensive analysis, and generates actionable business strategies without human intervention.

### Key Features

✅ **Autonomous Operation** - Fully automated analysis pipeline  
✅ **Multi-Agent Architecture** - Specialized agents for different tasks  
✅ **Data-Driven Insights** - Quantitative and qualitative analysis  
✅ **Strategic Recommendations** - Pricing, sales, and cost optimization  
✅ **Validation Layer** - Ensures recommendations are realistic and feasible  
✅ **Decision Intelligence** - Ranks and prioritizes strategies  
✅ **Comprehensive Reporting** - Detailed reports with visualizations  

## 🏗️ Architecture

### System Components

```
┌─────────────────────────────────────────────────────────────┐
│                   Main Orchestrator                         │
│                      (main.py)                              │
└─────────────────────────────────────────────────────────────┘
                           │
         ┌─────────────────┼─────────────────┐
         ▼                 ▼                 ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│ Data Processing │ │     Agents      │ │    Modules      │
│     Module      │ │                 │ │                 │
├─────────────────┤ ├─────────────────┤ ├─────────────────┤
│ • Load data     │ │ • Analysis      │ │ • Decision      │
│ • Clean data    │ │ • Reasoning     │ │   Intelligence  │
│ • Merge data    │ │ • Recommendation│ │ • Reporting     │
│ • Calculate     │ │ • Validation    │ │                 │
│   metrics       │ │                 │ │                 │
└─────────────────┘ └─────────────────┘ └─────────────────┘
```

### Agent Workflow

1. **Data Processing Module** - Ingests and processes CSV files
2. **Analysis Agent** - Performs quantitative analysis
3. **Reasoning Agent** - Generates qualitative insights using LLM
4. **Recommendation Agent** - Creates strategic recommendations
5. **Validation Agent** - Validates feasibility of recommendations
6. **Decision Intelligence** - Ranks and prioritizes strategies
7. **Reporting Module** - Generates comprehensive reports

## 📂 Project Structure

```
autonomous_business_analyst/
│
├── data/                          # Sample data files
│   ├── sales.csv                  # Sales transactions
│   ├── costs.csv                  # Cost structure
│   └── products.csv               # Product catalog
│
├── agents/                        # Autonomous agents
│   ├── analysis_agent.py          # Quantitative analysis
│   ├── reasoning_agent.py         # Qualitative reasoning (LLM)
│   ├── recommendation_agent.py    # Strategy generation
│   └── validation_agent.py        # Recommendation validation
│
├── modules/                       # System modules
│   ├── data_processing.py         # Data pipeline
│   ├── decision_intelligence.py   # Decision making
│   └── reporting.py               # Report generation
│
├── outputs/                       # Generated outputs (created at runtime)
│   ├── business_analysis_report.txt
│   └── business_analysis_charts.png
│
├── main.py                        # Main orchestrator
├── config.py                      # Configuration
├── requirements.txt               # Dependencies
└── README.md                      # This file
```

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Step 1: Clone or Download

```bash
cd autonomous_business_analyst
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## ⚙️ Configuration

### Option 1: Run with Mock LLM (No API Key Required)

The system works out-of-the-box with intelligent mock responses. No setup needed!

### Option 2: Use Real LLM (Optional)

To use real LLM capabilities (OpenAI GPT-4):

1. Get an OpenAI API key from https://platform.openai.com/

2. Set the API key as an environment variable:

```bash
# On Windows (Command Prompt):
set OPENAI_API_KEY=your-api-key-here

# On Windows (PowerShell):
$env:OPENAI_API_KEY="your-api-key-here"

# On macOS/Linux:
export OPENAI_API_KEY=your-api-key-here
```

3. Or edit `config.py` and set the API key directly (not recommended for production):

```python
OPENAI_API_KEY = "your-api-key-here"
```

### Customization

Edit `config.py` to customize:

- **LLM Model**: Change `LLM_MODEL` (e.g., "gpt-3.5-turbo", "gpt-4")
- **Target Profit Margin**: Adjust `TARGET_PROFIT_MARGIN`
- **Minimum Sales Threshold**: Modify `MINIMUM_SALES_THRESHOLD`
- **Chart Generation**: Enable/disable with `GENERATE_CHARTS`

## 🎮 Usage

### Run the Complete Analysis

```bash
python main.py
```

### What Happens

The system will automatically:

1. ✅ Load and process data from CSV files
2. ✅ Analyze business performance metrics
3. ✅ Generate insights using AI reasoning
4. ✅ Create strategic recommendations
5. ✅ Validate all recommendations
6. ✅ Rank and prioritize strategies
7. ✅ Generate comprehensive report with charts

### Expected Output

```
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║              🤖 AUTONOMOUS BUSINESS ANALYST AI SYSTEM 🤖                  ║
║                                                                           ║
║                  Multi-Agent Architecture for Business Intelligence       ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝

🎯 Mission: Analyze business data, identify insights, and generate strategies
📊 Data-Driven | 🧠 AI-Powered | ⚡ Fully Automated

[... execution log ...]

📄 Output Files:
   • Business Report: outputs/business_analysis_report.txt
   • Visualizations: outputs/business_analysis_charts.png
```

## 📊 Sample Data

The project includes realistic sample data:

### Products
- Premium Laptop (Electronics) - $1,200
- Office Chair (Furniture) - $350
- Wireless Mouse (Electronics) - $45
- Standing Desk (Furniture) - $800
- USB-C Hub (Electronics) - $65

### Time Period
- 6 months of sales data (July - December 2024)

### Characteristics
- 5 products with varying profitability
- At least one loss-making product (Standing Desk)
- Different cost structures
- Realistic sales patterns

## 🎯 What the System Analyzes

### Quantitative Analysis
- Total revenue, cost, and profit
- Profit margins by product
- Loss-making products identification
- Sales volume trends
- Month-over-month growth
- Product performance rankings

### Qualitative Insights
- Business health assessment
- Performance driver identification
- Root cause analysis of losses
- Success factor identification
- Trend interpretation

### Strategic Recommendations
- **Pricing Strategies**: Price adjustments for each product
- **Sales Strategies**: Growth tactics and marketing plans
- **Cost Reduction**: Optimization opportunities
- **Target Achievement**: Plans to reach profit goals

### Validation
- Feasibility assessment
- Risk evaluation
- Approval/rejection of recommendations
- Warning identification

### Decision Intelligence
- Strategy ranking and scoring
- ROI-based prioritization
- Optimal scenario selection
- Actionable prioritized plans

## 📈 Output Files

### 1. Business Analysis Report (`outputs/business_analysis_report.txt`)

Comprehensive text report including:
- Executive Summary
- Detailed Analysis
- Strategic Recommendations
- Target Profit Plan
- Prioritized Action Plan
- Validation Summary

### 2. Visualizations (`outputs/business_analysis_charts.png`)

Six professional charts:
1. Product Profitability (Bar Chart)
2. Revenue vs Cost Comparison
3. Monthly Revenue & Profit Trends
4. Profit Margin by Product
5. Sales Volume Distribution
6. Overall Financial Distribution (Pie Chart)

## 🔧 Customization

### Using Your Own Data

Replace the CSV files in the `data/` directory:

**sales.csv** format:
```csv
month,product_id,units_sold,discount_percent
2024-07,P001,45,5
```

**costs.csv** format:
```csv
product_id,manufacturing_cost,shipping_cost,marketing_cost,overhead_cost
P001,650,25,80,45
```

**products.csv** format:
```csv
product_id,product_name,category,unit_price
P001,Premium Laptop,Electronics,1200
```

### Extending the System

The modular architecture makes it easy to:

1. **Add New Agents**: Create new agent classes in `agents/`
2. **Add Analysis Types**: Extend `AnalysisAgent` with new methods
3. **Customize Recommendations**: Modify `RecommendationAgent` logic
4. **Add Validation Rules**: Extend `ValidationAgent` with new criteria
5. **Enhance Reports**: Add sections to `ReportGenerator`

## 🧪 Example Output

### Console Output
```
📂 Loading data files...
   ✓ Loaded 30 sales records
   ✓ Loaded 5 cost records
   ✓ Loaded 5 products

🧹 Cleaning data...
   ✓ Data cleaning completed

🔗 Merging datasets...
   ✓ Merged 30 records

💰 Calculating financial metrics...
   ✓ Revenue calculated
   ✓ Costs calculated
   ✓ Profit margins calculated

📊 Analysis Agent: Computing overall metrics...
   ✓ Total Revenue: $234,567.00
   ✓ Total Cost: $189,234.00
   ✓ Total Profit: $45,333.00
   ✓ Profit Margin: 19.34%
   ✓ Status: PROFIT

🔍 Analysis Agent: Identifying loss-making products...
   ⚠️  Standing Desk: Loss of $8,450.00

[... and more ...]
```

## 🤖 Agent Details

### Analysis Agent
- Computes financial metrics
- Identifies loss products
- Ranks performance
- Analyzes trends

### Reasoning Agent
- Interprets quantitative data
- Generates business insights
- Explains root causes
- Identifies success factors
- Uses LLM for natural language generation

### Recommendation Agent
- Suggests pricing adjustments
- Proposes sales strategies
- Identifies cost reduction opportunities
- Calculates target achievement plans

### Validation Agent
- Validates pricing recommendations
- Checks sales strategy feasibility
- Assesses cost reduction realism
- Generates validation summary

## 🎓 Learning Objectives

This project demonstrates:

- **Multi-Agent Systems**: Coordinating specialized AI agents
- **OOP Design**: Clean, modular, extensible architecture
- **Data Pipeline**: ETL processes with pandas
- **Business Intelligence**: Real-world data analysis
- **LLM Integration**: Using AI for reasoning and insights
- **Validation Logic**: Ensuring recommendations are practical
- **Decision Systems**: Automated strategy selection
- **Reporting**: Professional output generation

## 🐛 Troubleshooting

### Issue: ModuleNotFoundError
**Solution**: Ensure all dependencies are installed
```bash
pip install -r requirements.txt
```

### Issue: Data files not found
**Solution**: Ensure you're running from the project root directory
```bash
cd autonomous_business_analyst
python main.py
```

### Issue: LLM API errors
**Solution**: The system automatically falls back to mock mode. If you want real LLM:
- Check API key is set correctly
- Verify API key has credits
- Check internet connection

### Issue: Charts not generating
**Solution**: Ensure matplotlib is installed and `GENERATE_CHARTS = True` in config.py

## 📝 License

This project is provided as-is for educational and commercial use.

## 🙏 Acknowledgments

Built with:
- Python
- Pandas for data processing
- Matplotlib for visualizations
- OpenAI API (optional) for LLM reasoning

## 📞 Support

For questions or issues:
1. Check this README
2. Review the code comments
3. Examine example outputs
4. Modify configuration as needed

## 🌐 Dashboard & API (Frontend + Backend)

A **React dashboard** in the `frontend/` folder and a **FastAPI backend** (`api.py`) let you run the same analysis from a web UI.

### Run the full stack

1. **Backend** (from project root):
   ```bash
   pip install -r requirements.txt
   uvicorn api:app --reload --port 8000
   ```
2. **Frontend** (in another terminal):
   ```bash
   cd frontend
   cp .env.example .env
   npm install
   npm run dev
   ```
3. Open **http://localhost:5173** – the dashboard uses the API at http://localhost:8000.

See **[CONNECTING.md](CONNECTING.md)** for details, API endpoints, and troubleshooting.

## 🚀 Future Enhancements

Potential improvements:
- Database integration
- Real-time data streaming
- Interactive dashboards
- A/B testing simulations
- Predictive forecasting
- Multi-company comparison
- Export to Excel/PDF
- API endpoint for external systems

---

**Built with ❤️ using Python and AI**

**Happy Analyzing! 🎉**
