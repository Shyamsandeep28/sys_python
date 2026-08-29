"""Lab: Exception Handling

This simple lab shows how exception handling works in Python.
Each section starts with a 'Command' comment before the logic code.
"""

print("Lab: Exception Handling")
print("------------------------")
print("Exception handling helps us manage errors without stopping the program.")

# Command: try
# Logic: Try to divide a number by zero.
try:
    result = 10 / 0
except ZeroDivisionError:
    print("\nCaught an error: Division by zero is not allowed.")

# Command: try
# Logic: Try to convert a non-numeric value to an integer.
try:
    number = int("hello")
except ValueError:
    print("Caught an error: Please enter a valid number.")

# Command: try
# Logic: Open a file that does not exist.
try:
    file = open("missing_file.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("Caught an error: File not found.")
finally:
    print("This always runs, whether there is an error or not.")

# Command: try
# Logic: Use else block when no exception occurs.
try:
    value = 25
    print("\nNo error occurred. Value is valid.")
except:
    print("An unexpected error happened.")
else:
    print("Else block: The try block worked successfully.")

print("\nProgram finished successfully.")
