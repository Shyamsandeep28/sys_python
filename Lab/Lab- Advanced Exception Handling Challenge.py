"""Lab: Advanced Exception Handling Challenge

This is a more advanced exception handling exercise in Python.
Each block is labeled with a command before the logic.
"""

print("Lab: Advanced Exception Handling Challenge")
print("----------------------------------------")
print("This lab shows advanced methods for handling errors in Python.")

# Command: try/except
# Logic: Handle division by zero safely.
try:
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter another number: "))
    result = num1 / num2
    print(f"Result: {result}")
except ZeroDivisionError:
    print("Error: You cannot divide by zero.")
except ValueError:
    print("Error: Please enter only numbers.")

# Command: nested try
# Logic: Check the list index and the value inside the list.
numbers = [10, 20, 30]
try:
    index = int(input("Enter an index to access from the list: "))
    try:
        print(f"Value at index {index}: {numbers[index]}")
    except IndexError:
        print("Error: Index is out of range for the list.")
except ValueError:
    print("Error: Index must be an integer value.")

# Command: raise
# Logic: Create a custom error when age is invalid.
class InvalidAgeError(Exception):
    pass

try:
    age = int(input("Enter your age: "))
    if age < 0:
        raise InvalidAgeError("Age cannot be negative.")
    elif age < 18:
        raise InvalidAgeError("You must be at least 18 years old.")
    else:
        print("Age is valid.")
except InvalidAgeError as e:
    print(f"Custom error: {e}")
except ValueError:
    print("Error: Age must be a valid number.")

# Command: try/except/finally
# Logic: Always display a message after trying to open a file.
try:
    file = open("demo_file.txt", "r")
    print(file.read())
except FileNotFoundError:
    print("Error: File not found. Please create the file first.")
finally:
    print("Finally block: This runs no matter what happens.")

# Command: else
# Logic: Show a success message only if no exception occurs.
try:
    x = 50
    y = 5
    answer = x / y
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
else:
    print(f"Else block: Division successful. Answer = {answer}")

print("\nExercise finished. You have successfully completed advanced exception handling.")
