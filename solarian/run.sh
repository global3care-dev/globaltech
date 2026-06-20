#!/bin/bash

# SOLARIAN Website Startup Script (Linux/Mac)
# This script sets up and runs the Flask application

echo ""
echo "==============================================="
echo "     SOLARIAN Solar Energy Website"
echo "==============================================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3 from python.org"
    exit 1
fi

echo "[✓] Python found: $(python3 --version)"

# Create virtual environment if not exists
if [ ! -d "venv" ]; then
    echo ""
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "[✓] Virtual environment created"
fi

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source venv/bin/activate
echo "[✓] Virtual environment activated"

# Install dependencies
echo ""
echo "Installing/updating requirements..."
pip install -q -r requirements.txt
echo "[✓] Requirements installed"

# Start Flask app
echo ""
echo "==============================================="
echo "Starting SOLARIAN Website..."
echo "==============================================="
echo ""
echo "Opening at: http://localhost:5000"
echo "Admin Login: http://localhost:5000/admin/login"
echo ""
echo "Press CTRL+C to stop the server"
echo ""

python app.py
