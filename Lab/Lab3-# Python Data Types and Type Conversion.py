# Python Data Types and Type Conversion

# Integer
age = 35

# Float
salary = 75000.50

# String
name = "Sandeep Kumar Sharma"

# Boolean
is_active = True

# Display values
print("Name:", name)
print("Age:", age)
print("Salary:", salary)
print("Active:", is_active)

# Check data types
print(type(name))
print(type(age))
print(type(salary))
print(type(is_active))

# Type Conversion

# String to Integer
age_text = "35"
age_number = int(age_text)

# String to Float
price_text = "999.50"
price = float(price_text)

# Integer to String
employee_id = 101
employee_id_text = str(employee_id)

# Integer to Boolean
is_available = bool(1)

print("Converted Age:", age_number)
print("Converted Price:", price)
print("Employee ID:", employee_id_text)
print("Available:", is_available)

# Real-world example: Product Billing

product_name = "Laptop"
product_price = "55000.50"
quantity = "2"

product_price = float(product_price)
quantity = int(quantity)

total_amount = product_price * quantity

print("Product:", product_name)
print("Price:", product_price)
print("Quantity:", quantity)
print("Total Amount:", total_amount)