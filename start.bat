@echo off
echo 🌸 Starting Waifu Chat Setup...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ from python.org
    pause
    exit /b 1
)

echo ✅ Python found

REM Check if Ollama is running
curl -s http://localhost:11434/api/version >nul 2>&1
if errorlevel 1 (
    echo ❌ Ollama is not running
    echo Please run 'ollama serve' in another terminal first
    echo Or install Ollama from https://ollama.ai
    pause
    exit /b 1
)

echo ✅ Ollama is running

REM Create virtual environment if it doesn't exist
if not exist venv (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo 🔄 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📥 Installing dependencies...
pip install -r requirements.txt

echo.
echo 🎉 Setup complete!
echo.
echo Choose how to run:
echo 1. Web interface (recommended)
echo 2. CLI interface
echo.
set /p choice="Enter your choice (1 or 2): "

if "%choice%"=="1" (
    echo 🌐 Starting web server...
    echo Open http://localhost:5000 in your browser
    python app.py
) else if "%choice%"=="2" (
    echo 💻 Starting CLI interface...
    python chat_cli.py
) else (
    echo Invalid choice. Starting web interface...
    python app.py
)
