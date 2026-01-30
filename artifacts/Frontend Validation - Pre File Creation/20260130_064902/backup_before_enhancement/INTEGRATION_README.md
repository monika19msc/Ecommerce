# New Project - Integration Guide

## 🚀 Quick Start

### Option 1: Docker Deployment (Recommended)
# Build and start all services
./deploy.sh

# Or manually:
docker-compose up --build

### Option 2: Manual Development
# Backend
cd src/backend
python models.py

# Frontend (in another terminal)
cd public
python -m http.server 3015

## 🌐 Access URLs

| Service | URL | Description |
|---------|-----|-------------|
| **Frontend** | http://localhost:3015 | Main application interface |
| **Backend API** | http://localhost:5008 | REST API endpoints |
| **Health Check** | http://localhost:5008/api/health | Service health status |

## 🧪 Testing Integration

### Automated Testing
# Run integration tests
python test_integration.py

### Manual Testing from UI
1. Open http://localhost:3015
2. Click **"Test API Integration"** button
3. Check browser console for results
4. Verify all endpoints are working

### Browser Console Testing
// Test backend health
fetch('http://localhost:5008/api/health')
  .then(r => r.json())
  .then(console.log);

// Test API endpoints
fetch('http://localhost:5008/api/projects')
  .then(r => r.json())
  .then(console.log);

## 🔧 Configuration

The application uses dynamic configuration via `public/config.js`:
- Automatically detects local vs Docker environment
- Configures API URLs based on hostname
- Enables CORS for cross-origin requests

## 📊 API Endpoints

8 total endpoints available:

- **POST** `/api/v1/auth/register` - /api/v1/auth/register
- **POST** `/api/v1/auth/login` - /api/v1/auth/login
- **POST** `/api/v1/auth/request-data-export` - /api/v1/auth/request-data-export
- **POST** `/api/v1/products` - /api/v1/products
- **POST** `/api/v1/products/search` - /api/v1/products/search
- **POST** `/api/v1/orders` - /api/v1/orders
- **POST** `/webhook/stripe` - /webhook/stripe
- **POST** `/api/v1/orders/{orderId}` - /api/v1/orders/{orderId}

## 🐳 Docker Services

- **Frontend**: React/HTML application on port 3015
- **Backend**: Python Spring API on port 5008
- **Network**: Internal Docker network for service communication
- **Volumes**: Persistent storage for uploads and exports

## 🔍 Troubleshooting

### Port Conflicts
# Check what's using the ports
lsof -i :3015
lsof -i :5008

# Kill processes if needed
kill -9 <PID>

### Docker Issues
# Restart services
docker-compose restart

# View logs
docker-compose logs -f

# Clean rebuild
docker-compose down
docker-compose up --build

### CORS Issues
- Ensure backend CORS is configured for frontend origin
- Check browser console for CORS errors
- Verify API_BASE_URL in config.js

## 📈 Monitoring

### Health Checks
- Backend: http://localhost:5008/api/health
- Frontend: http://localhost:3015 (should load without errors)

### Logs
# Docker logs
docker-compose logs -f

# Backend logs
docker-compose logs -f 697c399ba8322febbe052d3c_backend

# Frontend logs  
docker-compose logs -f 697c399ba8322febbe052d3c_frontend

## 🎯 Success Criteria

✅ **Integration Working When:**
- Frontend loads without errors
- "Test API Integration" button works
- Backend health check returns 200
- All API endpoints respond correctly
- CORS allows frontend-backend communication
- Docker containers are healthy

## 📞 Support

If integration issues persist:
1. Check Docker container health: `docker-compose ps`
2. Verify port availability: `netstat -tulpn | grep :3015`
3. Test backend directly: `curl http://localhost:5008/api/health`
4. Check browser console for JavaScript errors
5. Review Docker logs for service errors