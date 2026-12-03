
# Get numbers from user
num1 = float(input("Enter number1: "))
num2 = float(input("Enter number2: "))

# Get operation
operation = input("Enter operation (+,-,*,/): ").strip()

# Perform calculation
if operation == "+":
    result = num1 + num2

elif operation == "-":
    result = num1 - num2

elif operation == "*":
    result = num1 * num2

elif operation == "/":

    if num2 != 0:
        result = num1 / num2
    else:
        result = "Cannot divide by zero"

else:
    result = "No Operation selected"

# Display result
print("Result:", result)
