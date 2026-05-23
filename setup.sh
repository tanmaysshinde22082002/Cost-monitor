#!/bin/bash

# Cost Monitor - Automated Setup Script
# This script sets up the Cost Monitor application

echo "🚀 Cost Monitor - Setup Script"
echo "================================"

# Check Python version
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python version: $python_version"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "📚 Installing dependencies..."
pip install -r requirements.txt
echo "✓ Dependencies installed"

# Check for .env file
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found!"
    echo "   Create .env with: GROQ_API_KEY=your_key_here"
    echo "   Get free key at: https://console.groq.com"
else
    echo "✓ .env file found"
fi

echo ""
echo "================================"
echo "✅ Setup Complete!"
echo "================================"
echo ""
echo "Next steps:"
echo "1. Add your Groq API key to .env file"
echo "2. Run: python app.py"
echo "3. Open: http://localhost:5000"
echo ""
