
print("Welcome to the Mash Calculator! \n")

# Get input from the user
num1 = float(input("Enter the first number: "))
operation = input("Enter an operation (+, -, *, /): ")
num2 = float(input("Enter the second number: "))

# Perform calculation
if operation == "+":
    result = num1 + num2
    print(f"\n{num1} + {num2} = {result}")
elif operation == "-":
    result = num1 - num2
    print(f"\n{num1} - {num2} = {result}")
elif operation == "*":
    result = num1 * num2
    print(f"\n{num1} * {num2} = {result}")
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"\n{num1} / {num2} = {result}")
    else:
        print("\n Error: Division by zero is not allowed.")
else:
    print("\n Invalid operation. Please use +, -, *, or /.")
