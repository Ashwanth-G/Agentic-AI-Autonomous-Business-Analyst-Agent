# Connecting Frontend and Backend

This document explains how to run the **Autonomous Business Analyst** full stack: Python backend API + React frontend dashboard.

## Architecture

- **Backend (Python)**: `api.py` runs the same analysis pipeline as `main.py` and exposes results via REST API on port **8000**.
- **Frontend (React)**: Vite + TypeScript app in `frontend/` that consumes the API; dev server on port **5173**.

## Quick Start (Both Together)

### 1. Install backend dependencies

From the **project root** (`autonomous_business_analyst/`):

```bash
pip install -r requirements.txt
```

### 2. Start the backend API

From the **project root**:

```bash
uvicorn api:app --reload --port 8000
```

Or:

```bash
python api.py
```

Leave this terminal running. On first request (or when you open the frontend), the pipeline will run once and cache results.

- API base: http://localhost:8000  
- Swagger docs: http://localhost:8000/docs  
- Health: http://localhost:8000/api/health  

### 3. Configure and start the frontend

In a **second terminal**:

```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```

Then open: **http://localhost:5173**

The dashboard uses `VITE_API_BASE_URL` from `.env` (default `http://localhost:8000`), so it will talk to the backend you started in step 2.

## API Endpoints (Used by Frontend)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/overview` | KPIs: revenue, cost, profit, margin, status |
| GET | `/api/products` | All products with financial metrics |
| GET | `/api/loss-products` | Loss-making products + AI reason |
| POST | `/api/recommendation` | Body: `{"targetProfit": 25}` → strategies + scenarios |
| GET | `/api/report` | Full report summary for download |

## Environment Variables

### Backend

- Optional: `OPENAI_API_KEY` – if set, reasoning uses real LLM; otherwise mock mode is used.

### Frontend (`frontend/.env`)

- `VITE_API_BASE_URL` – backend URL (default: `http://localhost:8000`).

## Troubleshooting

- **CORS**: Backend allows `http://localhost:5173` and `http://127.0.0.1:5173`. If you use another origin, add it in `api.py` in `CORSMiddleware(allow_origins=[...])`.
- **Pipeline fails**: Ensure you run the backend from the **project root** so `data/` and `config.py` are found. Check `http://localhost:8000/api/health` for errors.
- **Frontend can’t reach API**: Confirm backend is running on 8000 and `VITE_API_BASE_URL` in `frontend/.env` matches it.

## Running CLI Only (No Frontend)

To run the original CLI pipeline and generate report/charts only:

```bash
python main.py
```

Outputs go to `outputs/` (report + charts). The dashboard uses the **same pipeline** via `api.py` and serves that data through the API.
