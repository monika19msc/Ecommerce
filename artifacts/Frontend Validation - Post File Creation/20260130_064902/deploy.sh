#!/bin/bash
# Deployment script for New Project
echo "🚀 Building and starting Docker Compose services..."

# Make sure we're in the right directory
cd "$(dirname "$0")"

# Build and start services
docker-compose up --build

echo "✅ Deployment complete. Frontend accessible on port 3015, Backend on port 5008."
echo "🌐 Frontend URL: http://localhost:3015"
echo "🔧 Backend URL: http://localhost:5008"
echo "📊 Health Check: http://localhost:5008/api/health"