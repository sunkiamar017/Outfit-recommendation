# 🚀 Deployment Guide

## 📋 Files Added

### ✅ `.gitignore` (app/.gitignore)
- Comprehensive Python gitignore
- Excludes: `__pycache__/`, `*.pyc`, virtual environments, IDE files
- Project-specific exclusions: `*.parquet`, `debug_*.py`, `test_*.py`

### ✅ `render.yaml` (app/render.yaml)
- Complete Render.com deployment configuration
- FastAPI backend service with health checks
- Auto-scaling, security headers, and environment variables
- Data disk mounting for persistent storage

### ✅ Health Check Endpoint (app/main.py)
- Added `/health` endpoint for deployment monitoring
- Returns service status and health information

## 🌐 Deployment Options

### Option 1: Render.com (Recommended)
1. **Push to GitHub**
   ```bash
   git add .
   git commit -m "Add deployment configuration"
   git push origin main
   ```

2. **Connect to Render**
   - Go to [render.com](https://render.com)
   - Connect your GitHub repository
   - Render will automatically detect `render.yaml`
   - Deploy with free tier

### Option 2: Railway
1. Install Railway CLI
2. Deploy:
   ```bash
   railway login
   railway deploy
   ```

### Option 3: Vercel
1. Install Vercel CLI
2. Deploy:
   ```bash
   vercel --prod
   ```

### Option 4: Heroku
1. Create `Procfile`:
   ```
   web: uvicorn main:app --host 0.0.0.0 --port $PORT
   ```
2. Deploy:
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

## 🔧 Environment Variables

Set these in your deployment platform:

```bash
PYTHON_VERSION=3.11.0
PORT=10000
PYTHONPATH=/opt/render/project/src
PYTHONUNBUFFERED=1
```

## 📊 Service Endpoints

Once deployed, your API will be available at:

- **Main API**: `https://your-app-url.onrender.com`
- **Health Check**: `https://your-app-url.onrender.com/health`
- **API Docs**: `https://your-app-url.onrender.com/docs`
- **Recommendations**: `https://your-app-url.onrender.com/recommend_outfit`

## 🧪 Testing Deployment

Test your deployed API:

```bash
curl -X POST "https://your-app-url.onrender.com/recommend_outfit" \
  -H "Content-Type: application/json" \
  -d '{
    "height": 170,
    "weight": 70,
    "gender": "male",
    "occasion": "casual",
    "color_preference": "blue"
  }'
```

## 🔍 Health Check

Monitor service health:

```bash
curl "https://your-app-url.onrender.com/health"
```

Expected response:
```json
{
  "status": "healthy",
  "service": "outfit-recommender-api"
}
```

## 📱 Frontend Deployment

For the React frontend, deploy to:

- **Vercel** (recommended for React)
- **Netlify**
- **GitHub Pages**
- **Render** (as a separate service)

Update frontend API URL in production:
```typescript
const API_BASE_URL = 'https://your-backend-url.onrender.com';
```

## 🎯 Production Checklist

- [ ] Backend deployed and accessible
- [ ] Health check endpoint working
- [ ] API documentation available
- [ ] Frontend connected to backend
- [ ] Environment variables configured
- [ ] Data files properly mounted
- [ ] SSL certificates active
- [ ] Monitoring/logging enabled

## 🚨 Troubleshooting

### Common Issues:

1. **Data Loading Errors**
   - Ensure `data/` directory is properly mounted
   - Check file permissions on deployment

2. **Port Binding**
   - Use `$PORT` environment variable
   - Bind to `0.0.0.0` not `localhost`

3. **CORS Issues**
   - Update CORS origins for production domain
   - Remove wildcard `*` in production

4. **Memory Issues**
   - Monitor memory usage on deployment platform
   - Consider upgrading plan if needed

## 📈 Scaling

The `render.yaml` includes auto-scaling configuration:
- **Min Instances**: 1
- **Max Instances**: 3
- **Target CPU**: 75%
- **Target Memory**: 75%

Adjust based on your traffic requirements.

## 🔒 Security

Production security measures included:
- Security headers (CSP, XSS protection, HSTS)
- Forwarded headers support
- Environment variable isolation
- No sensitive data in code

Your outfit recommendation system is now ready for production deployment! 🎉
