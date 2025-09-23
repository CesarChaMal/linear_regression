@echo off
echo Running Linear Regression Examples...

REM Try different Python commands
python --version >nul 2>&1
if %errorlevel% == 0 (
    python linear_regression.py
) else (
    python3 --version >nul 2>&1
    if %errorlevel% == 0 (
        python3 linear_regression.py
    ) else (
        echo Error: Python not found. Please install Python 3.x
        pause
        exit /b 1
    )
)
pause