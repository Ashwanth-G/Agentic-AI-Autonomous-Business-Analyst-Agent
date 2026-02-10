# 🚀 Quick Start Guide

## Get Running in 3 Minutes!

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the System
```bash
python main.py
```

That's it! The system will automatically:
- ✅ Process the sample data
- ✅ Analyze business performance
- ✅ Generate recommendations
- ✅ Create a comprehensive report

### Step 3: View Results

Check the `outputs/` folder for:
- 📄 `business_analysis_report.txt` - Full business report
- 📊 `business_analysis_charts.png` - Visual analysis charts

## What You'll Get

### Report Includes:
- Executive Summary
- Detailed Financial Analysis
- Loss-Making Products Identification
- Strategic Recommendations (Pricing, Sales, Cost)
- Target Profit Achievement Plan
- Prioritized Action Plan
- Validation Results

### Charts Include:
- Product Profitability
- Revenue vs Cost Comparison
- Monthly Trends
- Profit Margins
- Sales Volume
- Financial Distribution

## Customization

### Use Your Own Data
Replace files in `data/` folder with your own CSV files:
- `sales.csv` - Your sales data
- `costs.csv` - Your cost structure
- `products.csv` - Your product catalog

### Configure Settings
Edit `config.py` to change:
- Target profit margin
- LLM model (if using API)
- Chart settings
- Other parameters

## Optional: Use Real LLM

For enhanced insights with OpenAI GPT:

```bash
# Set your API key
export OPENAI_API_KEY=your-key-here

# Then run
python main.py
```

## Troubleshooting

**Issue**: Missing dependencies
**Fix**: `pip install -r requirements.txt`

**Issue**: Data not found
**Fix**: Run from project root directory

**Issue**: Charts not showing
**Fix**: Ensure matplotlib is installed

## Example Execution Time
- Data Processing: ~0.2s
- Analysis: ~0.3s
- Report Generation: ~0.5s
- **Total: ~1.5 seconds**

## Next Steps

1. ✅ Run the system
2. 📖 Read the generated report
3. 📊 Review the charts
4. 🎯 Implement recommendations
5. 🔄 Iterate with your own data

**Happy Analyzing! 🎉**

For detailed documentation, see [README.md](README.md)
