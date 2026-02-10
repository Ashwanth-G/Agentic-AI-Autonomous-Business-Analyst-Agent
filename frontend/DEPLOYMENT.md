# Deployment Guide

## Building for Production

### 1. Install Dependencies
```bash
npm install
```

### 2. Configure Environment
Create a `.env.production` file:
```env
VITE_API_BASE_URL=https://your-api-domain.com
```

### 3. Build
```bash
npm run build
```

This creates an optimized production build in the `dist/` directory.

### 4. Preview Locally
```bash
npm run preview
```

## Deployment Options

### Option 1: Vercel (Recommended)

1. Install Vercel CLI:
```bash
npm install -g vercel
```

2. Deploy:
```bash
vercel
```

3. Follow the prompts to link your project

4. Set environment variables in Vercel dashboard:
   - `VITE_API_BASE_URL`: Your backend API URL

### Option 2: Netlify

1. Install Netlify CLI:
```bash
npm install -g netlify-cli
```

2. Build and deploy:
```bash
npm run build
netlify deploy --prod --dir=dist
```

3. Configure environment variables in Netlify dashboard

### Option 3: AWS S3 + CloudFront

1. Build the project:
```bash
npm run build
```

2. Upload `dist/` contents to S3 bucket

3. Configure bucket for static website hosting

4. Create CloudFront distribution pointing to S3

5. Set environment variables before build

### Option 4: Docker

Create `Dockerfile`:
```dockerfile
FROM node:18-alpine as build

WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

Create `nginx.conf`:
```nginx
server {
    listen 80;
    server_name localhost;
    root /usr/share/nginx/html;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }

    location /api {
        proxy_pass http://backend:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

Build and run:
```bash
docker build -t business-dashboard .
docker run -p 80:80 business-dashboard
```

## Environment Variables

Required environment variables:

- `VITE_API_BASE_URL`: Backend API URL (e.g., `https://api.example.com`)

## Backend Deployment

### FastAPI Backend on Railway/Render

1. Create `requirements.txt`:
```txt
fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
python-multipart==0.0.6
```

2. Create `Procfile`:
```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

3. Deploy to Railway or Render

4. Update frontend `VITE_API_BASE_URL` with backend URL

## Post-Deployment Checklist

- [ ] Verify all API endpoints are accessible
- [ ] Test dark/light mode toggle
- [ ] Confirm charts render correctly
- [ ] Validate all routes work with browser refresh
- [ ] Check mobile responsiveness
- [ ] Test error handling scenarios
- [ ] Verify CORS configuration
- [ ] Monitor performance metrics
- [ ] Set up error tracking (optional: Sentry)
- [ ] Configure analytics (optional: Google Analytics)

## Performance Optimization

### Code Splitting
Routes are already code-split with React Router.

### Asset Optimization
Vite automatically:
- Minifies JavaScript and CSS
- Optimizes images
- Generates efficient chunks

### CDN Configuration
For optimal performance:
1. Deploy static assets to CDN
2. Configure cache headers
3. Enable compression (gzip/brotli)

### Caching Strategy
Recommended cache headers:
```
Cache-Control: public, max-age=31536000, immutable  # For hashed assets
Cache-Control: no-cache  # For index.html
```

## Monitoring

### Error Tracking
Integrate Sentry:
```bash
npm install @sentry/react
```

### Performance Monitoring
Use Lighthouse CI or similar tools to track:
- First Contentful Paint
- Time to Interactive
- Cumulative Layout Shift

## Security Considerations

1. **HTTPS Only**: Always deploy with SSL/TLS
2. **CORS**: Configure backend with specific allowed origins
3. **API Keys**: Never commit API keys to version control
4. **CSP Headers**: Configure Content Security Policy
5. **Rate Limiting**: Implement on backend API

## Rollback Strategy

1. Keep previous build artifacts
2. Use version tags in deployment
3. Configure automated rollback on errors
4. Test staging environment before production

## Scaling

For high traffic:
1. Enable CDN for static assets
2. Implement backend caching (Redis)
3. Use load balancers for backend
4. Consider serverless functions for specific operations
5. Monitor and optimize database queries

---

For production support, monitor error logs and user feedback continuously.
