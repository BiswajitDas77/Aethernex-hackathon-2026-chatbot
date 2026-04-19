#!/bin/bash
# Unix/Linux/Mac Start Script for Autism Care Companion

echo ""
echo "==================================================="
echo " AUTISM CARE COMPANION - STARTUP SCRIPT"
echo "==================================================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 not found!"
    echo "Please install Python 3.9+ from python.org"
    exit 1
fi

python3 --version
echo "[1/4] Checking Python... OK"

# Create virtual environment if needed
if [ ! -d "venv" ]; then
    echo "[2/4] Creating virtual environment..."
    python3 -m venv venv
else
    echo "[2/4] Virtual environment exists... OK"
fi

# Activate virtual environment
echo "[3/4] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to activate virtual environment"
    exit 1
fi
echo "[3/4] Virtual environment activated... OK"

# Install dependencies
echo "[4/4] Installing dependencies..."
pip install -r requirements.txt -q
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo "[4/4] Dependencies installed... OK"

echo ""

# Check for API key
if [ ! -f ".env" ]; then
    echo ""
    echo "⚠️  WARNING: .env file not found!"
    echo ""
    echo "You need an Anthropic API key to run this."
    echo ""
    echo "Steps:"
    echo "  1. Go to https://console.anthropic.com"
    echo "  2. Get your API key"
    echo "  3. Create .env file with: ANTHROPIC_API_KEY=sk-ant-your-key"
    echo ""
    echo "Or set environment variable:"
    echo "  export ANTHROPIC_API_KEY=sk-ant-your-key"
    echo ""
else
    echo ".env file found... OK"
fi

echo ""
echo "==================================================="
echo " ✓ Setup complete! Starting server..."
echo "==================================================="
echo ""
echo "Server running at: http://localhost:8000"
echo "API Docs at:      http://localhost:8000/docs"
echo "Web UI:           http://localhost:8000 (open index.html)"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python main.py

if [ $? -ne 0 ]; then
    echo ""
    echo "ERROR: Server failed to start"
    echo "Check the error messages above"
    exit 1
fi
