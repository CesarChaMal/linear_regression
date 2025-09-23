#!/usr/bin/env python3
"""Linear Regression Algorithm Examples

This module demonstrates six different linear regression approaches:

Original Examples:
1. Basic two-point linear regression
2. Multi-feature regression with two variables  
3. Three-point regression with residual adjustment

Theory Guide Examples:
4. Ice cream sales vs temperature
5. Pizza sales vs temperature (hands-on exercise)
6. House prices vs bedrooms and age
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

def ice_cream_sales():
    """Ice cream sales prediction based on temperature
    
    Demonstrates basic linear regression with temperature vs sales data
    from the theory guide examples
    """
    print("=== Ice Cream Sales Example ===")
    
    # Data from theory guide: temperature vs ice cream sales
    temp1, sales1 = 70, 50  # 70°F → 50 ice creams
    temp2, sales2 = 90, 90  # 90°F → 90 ice creams
    
    # Calculate slope: sales change per degree
    b = (sales2 - sales1) / (temp2 - temp1)  # (90-50)/(90-70) = 2
    
    # Calculate y-intercept: sales at 0°F
    a = sales1 - (b * temp1)  # 50 - (2*70) = -90
    
    # Test our formula with known data point
    temp_test = 80  # Should give 70 ice creams
    sales_predicted = a + (b * temp_test)
    
    # Make new prediction
    temp_new = 100  # Predict sales at 100°F
    sales_new = a + (b * temp_new)
    
    print(f"Formula: Sales = {a} + ({b} × Temperature)")
    print(f"At {temp_test}°F: {sales_predicted} ice creams (should be 70)")
    print(f"At {temp_new}°F: {sales_new} ice creams (new prediction)")

def pizza_sales():
    """Pizza sales prediction based on temperature
    
    Demonstrates the hands-on exercise from the theory guide
    """
    print("=== Pizza Sales Exercise ===")
    
    # Data from theory guide exercise
    temp1, pizzas1 = 60, 80   # 60°F → 80 pizzas
    temp2, pizzas2 = 80, 120  # 80°F → 120 pizzas
    
    # Calculate slope: pizzas per degree
    b = (pizzas2 - pizzas1) / (temp2 - temp1)  # (120-80)/(80-60) = 2
    
    # Calculate y-intercept: pizzas at 0°F
    a = pizzas1 - (b * temp1)  # 80 - (2*60) = -40
    
    # Test prediction at 70°F
    temp_test = 70
    pizzas_predicted = a + (b * temp_test)
    
    print(f"Slope: {b} pizzas per degree")
    print(f"Y-intercept: {a} pizzas at 0°F")
    print(f"Formula: Pizzas = {a} + ({b} × Temperature)")
    print(f"At {temp_test}°F: {pizzas_predicted} pizzas")

def house_price_bedrooms_age():
    """House price prediction using bedrooms and age
    
    Demonstrates multi-feature regression from theory guide
    """
    print("=== House Price (Bedrooms + Age) ===")
    
    # Data from theory guide: [bedrooms, age], price
    house1 = [2, 10, 200]  # 2 bedrooms, 10 years old, $200k
    house2 = [4, 15, 280]  # 4 bedrooms, 15 years old, $280k
    
    bedrooms1, age1, price1 = house1
    bedrooms2, age2, price2 = house2
    
    # Calculate slopes for each feature
    # Note: This is simplified - real multi-regression needs matrix math
    bedroom_effect = (price2 - price1) / (bedrooms2 - bedrooms1)  # price per bedroom
    age_effect = (price2 - price1) / (age2 - age1)  # price per year
    
    # Calculate base price (simplified approach)
    base_price = price1 - (bedroom_effect * bedrooms1) - (age_effect * age1)
    
    # Predict price for 3-bedroom, 5-year-old house
    new_bedrooms, new_age = 3, 5
    predicted_price = base_price + (bedroom_effect * new_bedrooms) + (age_effect * new_age)
    
    print(f"Price per bedroom: ${bedroom_effect}k")
    print(f"Price per year of age: ${age_effect}k")
    print(f"Base price: ${base_price}k")
    print(f"Formula: Price = {base_price} + ({bedroom_effect} × Bedrooms) + ({age_effect} × Age)")
    print(f"3-bedroom, 5-year house: ${predicted_price}k")

if __name__ == "__main__":
    # Run original examples
    print("=== ORIGINAL EXAMPLES ===")
    two_data_points()
    print()
    two_features()
    print()
    three_samples_residual()
    
    print("\n" + "="*50)
    print("=== THEORY GUIDE EXAMPLES ===")
    print("="*50)
    
    # Run theory guide examples
    ice_cream_sales()
    print()
    pizza_sales()
    print()
    house_price_bedrooms_age()