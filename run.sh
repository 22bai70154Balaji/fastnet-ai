#!/bin/bash

# Kill any existing processes on ports 8000 and 8501
lsof -ti:8000 | xargs kill -9 2>/dev/null
lsof -ti:8501 | xargs kill -9 2>/dev/null

echo "🚀 Starting Call Center AI Assistant..."

# Start FastAPI backend in the background
echo "📦 Starting Backend (FastAPI) on port 8000..."
uvicorn backend.main:app --host 0.0.0.0 --port 8000 &

# Start Streamlit frontend
echo "🎨 Starting Frontend (Streamlit) on port 8501..."
streamlit run frontend/app.py --server.port 8501
