#!/usr/bin/env python3
"""Linear Regression Algorithm Examples

This module demonstrates three different linear regression approaches:
1. Basic two-point linear regression
2. Multi-feature regression with two variables
3. Three-point regression with residual adjustment
"""

def two_data_points():
    """Predict y location given 2 existing data points
    
    Uses the standard linear equation: y = a + bx
    where a is y-intercept and b is slope
    """
    print("=== Two Data Points ===")
    
    # Define two known data points
    x1, x2 = 3, 4  # x coordinates
    y1, y2 = 2, 4  # corresponding y coordinates
    
    # Calculate slope (rise over run)
    b = (y2 - y1)/(x2 - x1)  # slope = (y2-y1)/(x2-x1)
    
    # Calculate y-intercept using point-slope form: a = y - bx
    a = y1 - (b*x1)  # y-intercept
    
    # Predict y for a new x value
    x = 8  # new x value to predict
    y = a + (b*x)  # linear equation: y = a + bx
    
    print(f"a:{a}, b:{b}, y:{y}")

def two_features():
    """Predict house value given rooms and build year
    
    Uses multi-variable linear regression: y = a + b0*x0 + b1*x1
    where x0 = number of rooms, x1 = build year
    """
    print("=== Two Samples and Two Features ===")
    
    # Define training data: [rooms, year], price (in millions)
    x1, y1 = [3, 2015], 0.8  # 3 rooms, built 2015, $0.8M
    x2, y2 = [5, 2023], 1.6  # 5 rooms, built 2023, $1.6M
    
    # Calculate slope for rooms feature (b0)
    b0 = (y2 - y1)/(x2[0] - x1[0])  # price change per room
    
    # Calculate slope for year feature (b1)
    b1 = (y2 - y1)/(x2[1] - x1[1])  # price change per year
    
    # Calculate y-intercept: a = y - (b0*x0 + b1*x1)
    a = y1 - (b0 * x1[0] + b1 * x1[1])
    
    # Predict price for new house
    x = [4, 2021]  # 4 rooms, built 2021
    y = a + b0 * x[0] + b1 * x[1]  # multi-variable linear equation
    
    print(f"a:{a}, b0:{b0}, b1:{b1}, y:{y}")

def three_samples_residual():
    """Predict y with residual adjustment using 3 data points
    
    Uses first two points to create initial line, then adjusts
    y-intercept based on error (residual) from third point
    """
    print("=== Three Samples with Residual ===")
    
    # Define three known data points
    x1, x2, x3 = 3, 4, 7  # x coordinates
    y1, y2, y3 = 2, 4, 7  # corresponding y coordinates
    
    # Calculate slope using first two points
    b = (y2 - y1) / (x2 - x1)  # slope from points 1 and 2
    
    # Calculate initial y-intercept using first point
    a = y1 - (b * x1)  # initial y-intercept
    
    # Predict y3 using current line equation
    y3_pred = a + (b * x3)  # predicted y for x3
    
    # Calculate residual (prediction error)
    res = y3 - y3_pred  # actual - predicted
    
    # Adjust y-intercept to reduce error (simple adjustment)
    a += res / 3  # adjust intercept by 1/3 of residual
    
    # Predict y for new x value using adjusted line
    x = 6  # new x value to predict
    y = a + (b * x)  # prediction with adjusted line
    
    print(f"a:{a}, b:{b}, y:{y}, res:{res}")

if __name__ == "__main__":
    # Run all three linear regression examples
    two_data_points()
    print()
    two_features()
    print()
    three_samples_residual()