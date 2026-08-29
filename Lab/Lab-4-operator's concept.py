# Employee Performance and Salary Calculator

employee_name = "Rahul"
salary = 50000
bonus_percentage = 10
experience = 4
is_active = True

# Arithmetic Operators
bonus = salary * bonus_percentage / 100
total_salary = salary + bonus

# Assignment Operator
total_salary += 1000

# Comparison Operators
is_experienced = experience >= 3
is_high_salary = total_salary > 50000

# Logical Operators
eligible_for_bonus = is_active and experience >= 2
special_category = is_experienced or is_high_salary

# Membership Operator
departments = ["IT", "HR", "Finance", "Sales"]
employee_department = "IT"

is_it_employee = employee_department in departments

# Identity Operator
manager = None
has_manager = manager is not None

# Conditional Expression
performance = "Good" if total_salary >= 55000 else "Average"

# Output
print("Employee Name:", employee_name)
print("Basic Salary:", salary)
print("Bonus:", bonus)
print("Total Salary:", total_salary)

print("Experienced:", is_experienced)
print("High Salary:", is_high_salary)
print("Eligible for Bonus:", eligible_for_bonus)
print("Special Category:", special_category)
print("IT Employee:", is_it_employee)
print("Has Manager:", has_manager)
print("Performance:", performance)