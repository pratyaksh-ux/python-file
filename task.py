print("----- SIMPLE CALCULATOR -----")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("\nChoose operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Enter your choice (+, -, *, /): ")

if choice == "+":
    print("Result:", a + b)

elif choice == "-":
    print("Result:", a - b)

elif choice == "*":
    print("Result:", a * b)

elif choice == "/":
    
    if b == 0:
        print("Error! Division by zero is not allowed.")
    
    else:
        print("Result:", a / b)

else:
    print("Invalid operation selected.")