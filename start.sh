#!/bin/bash

# Waifu Chat - Ollama Pipeline Setup Script for Unix/Linux/macOS

echo "🌸 Starting Waifu Chat Setup..."
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed"
    echo "Please install Python 3.8+ from python.org"
    exit 1
fi

echo "✅ Python found"

# Check if Ollama is running
if ! curl -s http://localhost:11434/api/version > /dev/null 2>&1; then
    echo "❌ Ollama is not running"
    echo "Please run 'ollama serve' in another terminal first"
    echo "Or install Ollama from https://ollama.ai"
    exit 1
fi

echo "✅ Ollama is running"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

echo
echo "🎉 Setup complete!"
echo
echo "Choose how to run:"
echo "1. Web interface (recommended)"
echo "2. CLI interface"
echo

read -p "Enter your choice (1 or 2): " choice

case $choice in
    1)
        echo "🌐 Starting web server..."
        echo "Open http://localhost:5000 in your browser"
        python app.py
        ;;
    2)
        echo "💻 Starting CLI interface..."
        python chat_cli.py
        ;;
    *)
        echo "Invalid choice. Starting web interface..."
        python app.py
        ;;
esac
