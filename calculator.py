# Task 1 : Calculator CLI App

# Addition
def add(a,b):
    return a + b

# Substraction
def subtract(a,b):
    return a - b

# Multiplication
def multiply(a,b):
    return a * b

# Division
def divide(a,b):
    if b == 0:
        return "Error..! Cannot divide by ZERO."
    return a / b

# Main CALC Program 

while True:
    print("\n=== PYTHON CALCULATOR ===")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Divission (/)")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")
    if choice == "5":
        print("Thank you for using Calculator❤️")
        break
    if choice not in ["1","2","3","4"]:
        print("Invalid Choice!!! Please try again.")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            print("Result:", add(num1,num2))
        elif choice == "2":
            print("Result:", subtract(num1,num2))
        elif choice == "3":
            print("Result:", multiply(num1,num2))
        elif choice == "4":
            print("Result:", divide(num1,num2))
    except ValueError:
        print("Please enter valid numbers!")
