# 🚀 Quick Start Guide

## Get Up and Running in 5 Minutes

### Step 1: Install Dependencies
```bash
cd autonomous-business-analyst-dashboard
npm install
```

### Step 2: Set Up Environment
```bash
cp .env.example .env
```

Edit `.env` if your backend is not running on `http://localhost:8000`

### Step 3: Start Development Server
```bash
npm run dev
```

### Step 4: Open Browser
Navigate to: `http://localhost:5173`

## 🎯 What You'll See

1. **Dashboard** - Overview of business metrics with KPI cards
2. **Product Performance** - Charts and tables showing product data
3. **Loss Detection** - Analysis of underperforming products
4. **Strategy** - AI-powered recommendations
5. **Reports** - Comprehensive business reports

## 🔌 Backend Setup

If you don't have a backend yet, see `BACKEND.md` for a sample FastAPI implementation.

Quick backend setup:
```bash
# In a separate terminal
pip install fastapi uvicorn pydantic
python backend_example.py  # See BACKEND.md for code
```

## 🎨 Features to Try

- **Theme Toggle**: Click sun/moon icon in navbar
- **Navigation**: Use sidebar to explore different pages
- **Charts**: Interactive hover effects on all visualizations
- **Tables**: Automatic highlighting of best/worst performers
- **AI Recommendations**: Enter a target profit % and generate strategies
- **Reports**: Generate and download comprehensive reports

## 📱 Responsive Design

Try resizing your browser - the dashboard adapts to all screen sizes!

## ⚡ Next Steps

1. Review the full `README.md` for detailed documentation
2. Check `BACKEND.md` for API integration details
3. See `DEPLOYMENT.md` when ready to deploy
4. Customize colors and branding in `tailwind.config.js`

## 🐛 Troubleshooting

**Port already in use?**
```bash
npm run dev -- --port 3000
```

**CORS errors?**
Make sure your backend allows requests from `http://localhost:5173`

**Dependencies not installing?**
Try deleting `node_modules` and `package-lock.json`, then run `npm install` again

## 📚 Documentation

- **README.md** - Full project documentation
- **BACKEND.md** - API implementation guide
- **DEPLOYMENT.md** - Production deployment guide

---

Need help? Check the documentation or review the code comments!
