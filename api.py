"""
FastAPI Backend for Autonomous Business Analyst
Exposes the analysis pipeline via REST API for the frontend dashboard.
Run with: uvicorn api:app --reload --port 8000
"""

import sys
import os
from datetime import datetime
from typing import List, Literal, Optional

# Ensure project root is on path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Backend pipeline imports
from config import Config
from modules.data_processing import DataProcessor
from agents.analysis_agent import AnalysisAgent
from agents.reasoning_agent import ReasoningAgent
from agents.recommendation_agent import RecommendationAgent
from agents.validation_agent import ValidationAgent
from modules.decision_intelligence import DecisionIntelligence
from modules.reporting import ReportGenerator

# ---------------------------------------------------------------------------
# Pydantic models (match frontend types)
# ---------------------------------------------------------------------------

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


StrategyFocus = Literal["balanced", "pricing", "sales", "cost", "turnaround"]


class RecommendationRequest(BaseModel):
    targetProfit: float
    strategyFocus: StrategyFocus = "balanced"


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


# ---------------------------------------------------------------------------
# Pipeline runner and cache
# ---------------------------------------------------------------------------

class PipelineCache:
    """Runs the analysis pipeline once and caches results for API endpoints."""
    _instance: Optional["PipelineCache"] = None
    _data_processor: Optional[DataProcessor] = None
    _processed_data = None
    _analysis_results = None
    _reasoning_insights = None
    _recommendations = None
    _validation_results = None
    _decisions = None
    _report_path: Optional[str] = None
    _initialized: bool = False
    _error: Optional[str] = None

    @classmethod
    def get(cls) -> "PipelineCache":
        if cls._instance is None:
            cls._instance = PipelineCache()
        return cls._instance

    @classmethod
    def reset(cls) -> None:
        """Invalidate cache so next request re-runs pipeline (e.g. after CSV upload)."""
        if cls._instance is not None:
            cls._instance._initialized = False
            cls._instance._error = None
            cls._instance._data_processor = None
            cls._instance._processed_data = None
            cls._instance._analysis_results = None
            cls._instance._reasoning_insights = None
            cls._instance._recommendations = None
            cls._instance._validation_results = None
            cls._instance._decisions = None
            cls._instance._report_path = None

    def ensure_initialized(self) -> None:
        if self._initialized:
            if self._error:
                raise HTTPException(status_code=503, detail=self._error)
            return
        try:
            self._run_pipeline()
            self._initialized = True
        except Exception as e:
            self._error = str(e)
            raise HTTPException(status_code=503, detail=f"Pipeline failed: {self._error}")

    def _run_pipeline(self) -> None:
        Config.create_output_dir()
        dp = DataProcessor()
        success, merged_df = dp.process_all()
        if not success or merged_df is None:
            raise RuntimeError("Data processing failed")
        self._data_processor = dp
        self._processed_data = merged_df

        aa = AnalysisAgent(self._processed_data)
        self._analysis_results = aa.run_full_analysis()
        if not self._analysis_results:
            raise RuntimeError("Analysis failed")

        use_mock = not Config.OPENAI_API_KEY
        ra = ReasoningAgent(use_mock=use_mock)
        self._reasoning_insights = ra.run_full_reasoning(self._analysis_results)
        if not self._reasoning_insights:
            raise RuntimeError("Reasoning failed")

        rec_agent = RecommendationAgent(self._processed_data, self._analysis_results)
        self._recommendations = rec_agent.run_full_recommendations()
        if not self._recommendations:
            raise RuntimeError("Recommendations failed")

        va = ValidationAgent(self._recommendations, self._analysis_results)
        self._validation_results = va.run_full_validation()
        if not self._validation_results:
            raise RuntimeError("Validation failed")

        di = DecisionIntelligence(self._recommendations, self._validation_results)
        self._decisions = di.run_full_decision_making()
        if not self._decisions:
            raise RuntimeError("Decision intelligence failed")

        rg = ReportGenerator(
            self._processed_data,
            self._analysis_results,
            self._reasoning_insights,
            self._recommendations,
            self._validation_results,
            self._decisions,
        )
        self._report_path = rg.generate_full_report()

    def get_overview(self) -> Overview:
        self.ensure_initialized()
        m = self._analysis_results["overall_metrics"]
        total_revenue = m["total_revenue"]
        total_cost = m["total_cost"]
        net_profit = m["total_profit"]
        margin = m["overall_profit_margin"]
        status: Literal["profit", "loss"] = "profit" if m["is_profitable"] else "loss"
        return Overview(
            totalRevenue=round(total_revenue, 2),
            totalCost=round(total_cost, 2),
            netProfit=round(net_profit, 2),
            profitMargin=round(margin, 2),
            status=status,
        )

    def get_products(self) -> List[Product]:
        self.ensure_initialized()
        df = self._processed_data
        agg = df.groupby(["product_id", "product_name", "category"]).agg(
            revenue=("revenue", "sum"),
            total_cost=("total_cost", "sum"),
            profit=("profit", "sum"),
            units_sold=("units_sold", "sum"),
        ).reset_index()
        products: List[Product] = []
        for _, row in agg.iterrows():
            rev = float(row["revenue"])
            cost = float(row["total_cost"])
            profit = float(row["profit"])
            margin = (profit / rev * 100) if rev > 0 else 0
            products.append(
                Product(
                    id=str(row["product_id"]),
                    name=str(row["product_name"]),
                    category=str(row["category"]),
                    revenue=round(rev, 2),
                    cost=round(cost, 2),
                    profit=round(profit, 2),
                    margin=round(margin, 2),
                    units=int(row["units_sold"]),
                )
            )
        return products

    def get_loss_products(self) -> List[LossProduct]:
        self.ensure_initialized()
        products = self.get_products()
        loss_list = [p for p in products if p.profit < 0]
        reason = (self._reasoning_insights or {}).get(
            "loss_products_explanation",
            "Analysis indicates cost structure or pricing issues. Review unit economics and consider price adjustments or cost reduction.",
        )
        return [
            LossProduct(
                **p.model_dump(),
                reason=reason,
            )
            for p in loss_list
        ]

    def _build_strategies_for_focus(self, focus: str) -> List[Strategy]:
        """Build strategy list based on user condition/focus."""
        strategies: List[Strategy] = []
        sid = 1
        pricing = self._recommendations.get("pricing", [])
        sales = self._recommendations.get("sales_strategies", [])
        cost = self._recommendations.get("cost_reduction", [])
        loss_product_ids = {p["product_id"] for p in self._analysis_results.get("loss_products", [])}

        def add_pricing(pr: dict) -> None:
            nonlocal sid
            strategies.append(
                Strategy(
                    id=f"p-{sid}",
                    title=f"Pricing: {pr.get('product_name', '')}",
                    description=pr.get("rationale", ""),
                    impact=pr.get("expected_impact", ""),
                    difficulty="medium" if pr.get("action") != "MAINTAIN" else "low",
                    timeline="1-3 months",
                )
            )
            sid += 1

        def add_sales(ss: dict) -> None:
            nonlocal sid
            actions = ss.get("actions", [])
            strategies.append(
                Strategy(
                    id=f"s-{sid}",
                    title=f"{ss.get('product_name', '')}: {ss.get('strategy', 'Sales')}",
                    description="; ".join(actions[:2]) if actions else "",
                    impact=ss.get("expected_outcome", ""),
                    difficulty="medium",
                    timeline="3-6 months",
                )
            )
            sid += 1

        def add_cost(cr: dict) -> None:
            nonlocal sid
            strategies.append(
                Strategy(
                    id=f"c-{sid}",
                    title=f"Cost: {cr.get('product_name', '')}",
                    description=f"Potential savings: ${cr.get('total_potential_savings', 0):,.2f}",
                    impact=f"{cr.get('potential_savings_pct', 0):.1f}% cost reduction potential",
                    difficulty="low",
                    timeline="3-6 months",
                )
            )
            sid += 1

        if focus == "pricing":
            for pr in pricing:
                add_pricing(pr)
        elif focus == "sales":
            for ss in sales:
                add_sales(ss)
        elif focus == "cost":
            for cr in cost:
                add_cost(cr)
        elif focus == "turnaround":
            added_pricing_ids = set()
            for pr in pricing:
                if pr.get("product_id") in loss_product_ids or pr.get("action") in ("INCREASE_PRICE", "OPTIMIZE_PRICE"):
                    add_pricing(pr)
                    added_pricing_ids.add(pr.get("product_id"))
            for pr in pricing:
                if pr.get("product_id") not in added_pricing_ids:
                    add_pricing(pr)
            for cr in cost:
                if cr.get("product_id") in loss_product_ids:
                    add_cost(cr)
            for cr in cost:
                if cr.get("product_id") not in loss_product_ids:
                    add_cost(cr)
            for ss in sales:
                if "RESTRUCTURE" in ss.get("strategy", "") or "EXIT" in ss.get("strategy", ""):
                    add_sales(ss)
            for ss in sales:
                if "RESTRUCTURE" not in ss.get("strategy", "") and "EXIT" not in ss.get("strategy", ""):
                    add_sales(ss)
        else:
            for pr in pricing:
                add_pricing(pr)
            for ss in sales[:3]:
                add_sales(ss)
            for cr in cost[:2]:
                add_cost(cr)

        if not strategies:
            strategies.append(
                Strategy(
                    id="1",
                    title="Maintain current strategy",
                    description="No major changes recommended.",
                    impact="Stable margins",
                    difficulty="low",
                    timeline="Ongoing",
                )
            )
        return strategies

    def get_recommendation(self, target_profit: float, strategy_focus: StrategyFocus = "balanced") -> RecommendationResponse:
        self.ensure_initialized()
        m = self._analysis_results["overall_metrics"]
        current_revenue = m["total_revenue"]
        current_cost = m["total_cost"]
        current_profit = m["total_profit"]
        current_margin = m["overall_profit_margin"]
        target_profit_val = current_revenue * (target_profit / 100)
        profit_gap = target_profit_val - current_profit

        strategies = self._build_strategies_for_focus(strategy_focus)

        scenarios: List[Scenario] = []
        scenarios.append(
            Scenario(
                name="Current State",
                revenue=round(current_revenue, 2),
                cost=round(current_cost, 2),
                profit=round(current_profit, 2),
                margin=round((current_profit / current_revenue * 100) if current_revenue > 0 else 0, 2),
            )
        )
        if current_revenue > 0:
            rev_growth_revenue = current_cost + target_profit_val
            rev_growth_revenue_r = round(rev_growth_revenue, 2)
            target_profit_r = round(target_profit_val, 2)
            scenarios.append(
                Scenario(
                    name="Revenue Growth",
                    revenue=rev_growth_revenue_r,
                    cost=round(current_cost, 2),
                    profit=target_profit_r,
                    margin=round((target_profit_r / rev_growth_revenue_r * 100) if rev_growth_revenue_r > 0 else 0, 2),
                )
            )
            cost_opt_cost = current_revenue - target_profit_val
            cost_opt_cost_r = round(cost_opt_cost, 2)
            scenarios.append(
                Scenario(
                    name="Cost Optimization",
                    revenue=round(current_revenue, 2),
                    cost=cost_opt_cost_r,
                    profit=target_profit_r,
                    margin=round((target_profit_val / current_revenue * 100) if current_revenue > 0 else 0, 2),
                )
            )
            hybrid_rev = current_revenue + profit_gap * 0.6
            hybrid_cost = current_cost - profit_gap * 0.4
            hybrid_rev_r = round(hybrid_rev, 2)
            hybrid_cost_r = round(hybrid_cost, 2)
            scenarios.append(
                Scenario(
                    name="Balanced Approach",
                    revenue=hybrid_rev_r,
                    cost=hybrid_cost_r,
                    profit=target_profit_r,
                    margin=round((target_profit_val / hybrid_rev_r * 100) if hybrid_rev_r > 0 else 0, 2),
                )
            )

        return RecommendationResponse(
            targetProfit=target_profit,
            strategies=strategies,
            scenarios=scenarios,
        )

    def get_report(self) -> Report:
        self.ensure_initialized()
        overview = self.get_overview()
        products = self.get_products()
        top_products = sorted(products, key=lambda p: p.profit, reverse=True)[:5]
        loss_products = self.get_loss_products()
        recommendations: List[str] = []
        for pr in self._recommendations.get("pricing", []):
            if pr.get("action") != "MAINTAIN":
                recommendations.append(
                    f"Pricing ({pr.get('product_name', '')}): {pr.get('rationale', '')}"
                )
        for ss in self._recommendations.get("sales_strategies", []):
            recommendations.append(
                f"Sales ({ss.get('product_name', '')}): {ss.get('strategy', '')} - {ss.get('expected_outcome', '')}"
            )
        for cr in self._recommendations.get("cost_reduction", []):
            recommendations.append(
                f"Cost ({cr.get('product_name', '')}): Potential savings ${cr.get('total_potential_savings', 0):,.2f}"
            )
        if not recommendations:
            recommendations.append("Maintain current strategy and monitor margins.")
        return Report(
            generatedAt=datetime.now().isoformat(),
            summary=ReportSummary(
                overview=overview,
                topProducts=top_products,
                lossProducts=loss_products,
                recommendations=recommendations[:10],
            ),
        )


# ---------------------------------------------------------------------------
# FastAPI app
# ---------------------------------------------------------------------------

app = FastAPI(
    title="Autonomous Business Analyst API",
    description="REST API for the business analyst dashboard (powered by the Python pipeline).",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def _log_routes():
    """Log registered routes at startup so we can confirm POST /api/upload is present."""
    for r in app.routes:
        if hasattr(r, "methods") and hasattr(r, "path"):
            methods = ",".join(sorted(r.methods - {"HEAD", "OPTIONS"})) if r.methods else ""
            print(f"  {methods} {r.path}")


@app.on_event("startup")
async def startup():
    print("Autonomous Business Analyst API starting. Registered routes:")
    _log_routes()
    print("  -> POST /api/upload is required for CSV upload. If missing, restart the server.\n")


@app.get("/api/overview", response_model=Overview)
async def get_overview():
    return PipelineCache.get().get_overview()


@app.get("/api/products", response_model=List[Product])
async def get_products():
    return PipelineCache.get().get_products()


@app.get("/api/loss-products", response_model=List[LossProduct])
async def get_loss_products():
    return PipelineCache.get().get_loss_products()


@app.post("/api/recommendation", response_model=RecommendationResponse)
async def get_recommendation(request: RecommendationRequest):
    return PipelineCache.get().get_recommendation(request.targetProfit, request.strategyFocus)


@app.get("/api/report", response_model=Report)
async def get_report():
    return PipelineCache.get().get_report()


@app.get("/api/upload")
async def upload_get():
    """Hint: use POST with form fields sales, costs, products to upload CSV files."""
    return {"detail": "Use POST with multipart form: sales, costs, products (CSV files)"}


@app.post("/api/upload")
async def upload_data(
    sales: Optional[UploadFile] = File(None),
    costs: Optional[UploadFile] = File(None),
    products: Optional[UploadFile] = File(None),
):
    """
    Upload CSV files to replace data. Pipeline cache is invalidated so the next
    request uses the new data. At least one file must be provided.
    """
    if not any([sales, costs, products]):
        raise HTTPException(
            status_code=400,
            detail="At least one file required: sales, costs, or products",
        )
    data_dir = Config.DATA_DIR
    os.makedirs(data_dir, exist_ok=True)
    uploaded = []
    try:
        if sales:
            path = os.path.join(data_dir, "sales.csv")
            content = await sales.read()
            with open(path, "wb") as f:
                f.write(content)
            uploaded.append("sales")
        if costs:
            path = os.path.join(data_dir, "costs.csv")
            content = await costs.read()
            with open(path, "wb") as f:
                f.write(content)
            uploaded.append("costs")
        if products:
            path = os.path.join(data_dir, "products.csv")
            content = await products.read()
            with open(path, "wb") as f:
                f.write(content)
            uploaded.append("products")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save file: {e}")
    if not uploaded:
        raise HTTPException(
            status_code=400,
            detail="No file content received. Use form keys: sales, costs, products",
        )
    PipelineCache.reset()
    return {"message": "Upload successful", "files": uploaded}


@app.get("/api/health")
async def health():
    """Health check; returns 503 when pipeline is unavailable (REST convention)."""
    try:
        PipelineCache.get().ensure_initialized()
        return {"status": "ok", "initialized": True}
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Service unavailable: {e}")


@app.get("/")
async def root():
    return {
        "message": "Autonomous Business Analyst API",
        "docs": "/docs",
        "health": "/api/health",
        "endpoints": [
            "GET /api/overview",
            "GET /api/products",
            "GET /api/loss-products",
            "POST /api/recommendation",
            "GET /api/report",
            "POST /api/upload",
        ],
    }


if __name__ == "__main__":
    import uvicorn
    print("Starting Autonomous Business Analyst API on http://localhost:8000")
    print("Docs: http://localhost:8000/docs  |  Upload: POST http://localhost:8000/api/upload\n")
    uvicorn.run(app, host="0.0.0.0", port=8000)
