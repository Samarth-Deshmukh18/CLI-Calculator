print("Welcome to CLI Calculator") 

num1 = float(input("Enter first number: "))

num2 = float(input("Enter second number: "))

operation = input("Choose (+, -, *, /): ")

result = 0
if operation == "+":
    result = num1 + num2

if operation == "-":
    result = num1 - num2

if operation == "*":
    result = num1 * num2

if operation == "/":
    result = num1 / num2


print("Result:", result)