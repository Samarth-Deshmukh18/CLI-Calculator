print("Welcome to CLI Calculator") 

while True:

    num1 = float(input("Enter first number: "))

    num2 = float(input("Enter second number: "))

    operation = input("Choose (+, -, *, /): ")

    result = 0
    if operation == "+":
        result = num1 + num2

    elif operation == "-":
        result = num1 - num2

    elif operation == "*":
        result = num1 * num2

    elif operation == "/":
        if num2 == 0:
            print("Cannot divide by zero!")
        else:
            result = num1 / num2

    else:   
        print("Invalid Operation")


    print("Result:", result)
    choice = input("Do another calculation? (yes/no):  ")
    if choice == "no":
        break