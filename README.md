# Linear Regression

Simplified linear regression algorithm examples in Python with comprehensive comments explaining the mathematical concepts and implementation details.

## Files

- `linear_regression.py` - Main Python script with three commented linear regression examples
- `linear_regression.ipynb` - Original Jupyter notebook
- `THEORY.md` - Beginner-friendly explanation of linear regression concepts
- `run.bat` - Windows run script
- `run.sh` - Unix/Linux run script
- `.gitignore` - Git ignore file for Python projects

## Examples

1. **Two Data Points** - Basic linear regression using y = a + bx formula
   - Calculates slope and y-intercept from two points
   - Demonstrates fundamental linear equation concepts

2. **Two Features** - Multi-variable regression for house price prediction
   - Uses rooms and build year as features
   - Implements y = a + b0*x0 + b1*x1 equation
   - Shows real-world application with meaningful data

3. **Three Samples with Residual** - Enhanced regression with error correction
   - Creates initial line from first two points
   - Adjusts y-intercept based on third point residual
   - Demonstrates basic error correction technique

## Mathematical Concepts

- **Slope calculation**: (y2-y1)/(x2-x1)
- **Y-intercept**: y - bx
- **Linear equation**: y = a + bx
- **Multi-variable**: y = a + b0*x0 + b1*x1
- **Residual**: actual - predicted

## Usage

### Windows
```cmd
run.bat
```

### Unix/Linux/macOS
```bash
chmod +x run.sh
./run.sh
```

### Direct Python
```bash
python linear_regression.py
```

## Getting Started

New to linear regression? Start with `THEORY.md` for a beginner-friendly explanation of the concepts before diving into the code.

## Requirements

- Python 3.x
