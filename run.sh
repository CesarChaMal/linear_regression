#!/bin/bash
echo "Running Linear Regression Examples..."

# Try different Python commands
if command -v python3 &> /dev/null; then
    python3 linear_regression.py
elif command -v python &> /dev/null; then
    python linear_regression.py
else
    echo "Error: Python not found. Please install Python 3.x"
    exit 1
fi