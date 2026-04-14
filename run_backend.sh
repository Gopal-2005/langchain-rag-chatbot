#!/bin/bash
# Run FastAPI Backend

cd backend
echo "🚀 Starting FastAPI Backend..."
echo "API will be available at: http://localhost:8000"
echo "API Docs at: http://localhost:8000/docs"
echo ""
uvicorn main:app --reload --host 0.0.0.0 --port 8000
