@echo off
echo Starting SmartMeet Project...

cd backend

if not exist "venv" (
    echo Creating Python virtual environment...
    python -m venv venv
)

echo Activate virtual environment and install dependencies...
call venv\Scripts\activate
pip install -r requirements.txt

echo Starting Backend Server...
start "SmartMeet Backend" cmd /k "venv\Scripts\python main.py"

cd ..\frontend

echo Installing Frontend Dependencies...
call npm install

echo Starting Frontend Server...
start "SmartMeet Frontend" cmd /k "npm run dev"

echo.
echo ===================================================
echo SmartMeet is running!
echo Frontend: http://localhost:5173
echo Backend: http://localhost:8000
echo ===================================================
echo.
pause
