
# ==========================================
# Coding Clueless Telugu
# 30 Days Python Series
# Mini Project 01 - Python Calculator
# Clueless Today, Coder Tomorrow!
# ==========================================

print("Welcome to Python Calculator!")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

if b != 0:
    print("Division:", a / b)
else:
    print("Cannot divide by zero")
