# FastAPI Backend Implementation Guide

The **production backend** for this dashboard is **`api.py`** in the project root. It runs the same Python analysis pipeline as `main.py` and exposes results via REST.

**To run the backend** (from project root):

```bash
pip install -r requirements.txt
uvicorn api:app --reload --port 8000
```

See **[CONNECTING.md](../CONNECTING.md)** for full stack setup (backend + frontend).

---

Below is a **reference/sample** implementation (mock data) for development if you prefer not to run the full pipeline.

```python
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Literal
from datetime import datetime
import random

app = FastAPI(title="Business Analyst AI API")

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Models
class Overview(BaseModel):
    totalRevenue: float
    totalCost: float
    netProfit: float
    profitMargin: float
    status: Literal["profit", "loss"]

class Product(BaseModel):
    id: str
    name: str
    category: str
    revenue: float
    cost: float
    profit: float
    margin: float
    units: int

class LossProduct(Product):
    reason: str

class RecommendationRequest(BaseModel):
    targetProfit: float

class Strategy(BaseModel):
    id: str
    title: str
    description: str
    impact: str
    difficulty: Literal["low", "medium", "high"]
    timeline: str

class Scenario(BaseModel):
    name: str
    revenue: float
    cost: float
    profit: float
    margin: float

class RecommendationResponse(BaseModel):
    targetProfit: float
    strategies: List[Strategy]
    scenarios: List[Scenario]

class ReportSummary(BaseModel):
    overview: Overview
    topProducts: List[Product]
    lossProducts: List[LossProduct]
    recommendations: List[str]

class Report(BaseModel):
    generatedAt: str
    summary: ReportSummary

# Sample Data
SAMPLE_PRODUCTS = [
    Product(
        id="1", name="Premium Widget", category="Widgets",
        revenue=150000, cost=90000, profit=60000, margin=40.0, units=1500
    ),
    Product(
        id="2", name="Basic Gadget", category="Gadgets",
        revenue=80000, cost=85000, profit=-5000, margin=-6.25, units=2000
    ),
    Product(
        id="3", name="Deluxe Tool", category="Tools",
        revenue=120000, cost=70000, profit=50000, margin=41.67, units=1200
    ),
]

# Endpoints
@app.get("/api/overview", response_model=Overview)
async def get_overview():
    total_revenue = sum(p.revenue for p in SAMPLE_PRODUCTS)
    total_cost = sum(p.cost for p in SAMPLE_PRODUCTS)
    net_profit = total_revenue - total_cost
    profit_margin = (net_profit / total_revenue * 100) if total_revenue > 0 else 0
    
    return Overview(
        totalRevenue=total_revenue,
        totalCost=total_cost,
        netProfit=net_profit,
        profitMargin=profit_margin,
        status="profit" if net_profit > 0 else "loss"
    )

@app.get("/api/products", response_model=List[Product])
async def get_products():
    return SAMPLE_PRODUCTS

@app.get("/api/loss-products", response_model=List[LossProduct])
async def get_loss_products():
    loss_products = [p for p in SAMPLE_PRODUCTS if p.profit < 0]
    return [
        LossProduct(
            **p.dict(),
            reason="Cost of raw materials exceeds revenue from sales. Consider price increase or supplier negotiation."
        )
        for p in loss_products
    ]

@app.post("/api/recommendation", response_model=RecommendationResponse)
async def get_recommendation(request: RecommendationRequest):
    strategies = [
        Strategy(
            id="1",
            title="Optimize Supply Chain",
            description="Negotiate better rates with suppliers and optimize logistics to reduce cost by 15%",
            impact=f"Could increase profit margin by {request.targetProfit * 0.3:.1f}%",
            difficulty="medium",
            timeline="3-6 months"
        ),
        Strategy(
            id="2",
            title="Premium Product Launch",
            description="Introduce high-margin premium product line targeting enterprise customers",
            impact=f"Projected to add {request.targetProfit * 0.5:.1f}% to overall margin",
            difficulty="high",
            timeline="6-12 months"
        ),
        Strategy(
            id="3",
            title="Digital Marketing Campaign",
            description="Increase online presence and customer acquisition through targeted digital campaigns",
            impact=f"Expected margin improvement of {request.targetProfit * 0.2:.1f}%",
            difficulty="low",
            timeline="1-3 months"
        ),
    ]
    
    current_revenue = sum(p.revenue for p in SAMPLE_PRODUCTS)
    current_cost = sum(p.cost for p in SAMPLE_PRODUCTS)
    
    scenarios = [
        Scenario(
            name="Current State",
            revenue=current_revenue,
            cost=current_cost,
            profit=current_revenue - current_cost,
            margin=((current_revenue - current_cost) / current_revenue * 100) if current_revenue > 0 else 0
        ),
        Scenario(
            name="Optimistic",
            revenue=current_revenue * 1.2,
            cost=current_cost * 0.9,
            profit=current_revenue * 1.2 - current_cost * 0.9,
            margin=request.targetProfit * 1.1
        ),
        Scenario(
            name="Target",
            revenue=current_revenue * 1.1,
            cost=current_cost * 0.95,
            profit=current_revenue * 1.1 - current_cost * 0.95,
            margin=request.targetProfit
        ),
    ]
    
    return RecommendationResponse(
        targetProfit=request.targetProfit,
        strategies=strategies,
        scenarios=scenarios
    )

@app.get("/api/report", response_model=Report)
async def get_report():
    overview = await get_overview()
    products = await get_products()
    loss_products = await get_loss_products()
    
    top_products = sorted(products, key=lambda p: p.profit, reverse=True)[:5]
    
    recommendations = [
        "Focus on high-margin products like Premium Widget and Deluxe Tool",
        "Investigate and address losses in Basic Gadget immediately",
        "Consider discontinuing consistently unprofitable product lines",
        "Implement dynamic pricing strategy based on demand",
        "Invest in customer retention programs to increase lifetime value"
    ]
    
    return Report(
        generatedAt=datetime.now().isoformat(),
        summary=ReportSummary(
            overview=overview,
            topProducts=top_products,
            lossProducts=loss_products,
            recommendations=recommendations
        )
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

## Running the Backend

```bash
python main.py
```

Or with uvicorn directly:

```bash
uvicorn main:app --reload --port 8000
```

## Testing Endpoints

Use curl or tools like Postman to test:

```bash
# Overview
curl http://localhost:8000/api/overview

# Products
curl http://localhost:8000/api/products

# Loss Products
curl http://localhost:8000/api/loss-products

# Recommendations
curl -X POST http://localhost:8000/api/recommendation \
  -H "Content-Type: application/json" \
  -d '{"targetProfit": 25.0}'

# Report
curl http://localhost:8000/api/report
```

## API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
