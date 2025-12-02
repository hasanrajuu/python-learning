# variables.py
# Demonstrating Python variables and basic data types

# 1. Integer variable
age = 25
print("Age:", age)

# 2. Float variable
height = 5.9
print("Height:", height)

# 3. String variable
name = "Hasan"
print("Name:", name)

# 4. Boolean variable
is_student = True
print("Is Student:", is_student)

# 5. Multiple assignment
x, y, z = 10, 20, 30
print("x:", x, "y:", y, "z:", z)

# 6. Reassigning variables
language = "Python"
print("Learning:", language)
language = "JavaScript"
print("Now learning:", language)

# 7. Dynamic typing (Python allows changing types)
data = 100
print("Data as integer:", data)
data = "One Hundred"
print("Data as string:", data)

# 8. Constants (by convention, use uppercase names)
PI = 3.14159
print("PI:", PI)

# 9. Type checking
print("Type of age:", type(age))
print("Type of height:", type(height))
print("Type of name:", type(name))
print("Type of is_student:", type(is_student))

# 10. Example of variable naming conventions
user_name = "Alice"       # snake_case (preferred in Python)
UserName = "Bob"          # PascalCase (common in classes)
userName = "Charlie"      # camelCase (common in JavaScript)
print(user_name, UserName, userName)
