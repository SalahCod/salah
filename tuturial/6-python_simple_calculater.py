
# python_simple_calculator

import decimal
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter operator sign (+, -, *, /, %): ")


if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error: Division by zero"
elif operator == "%":
    if num2 != 0:
        result = num1 % num2
    else:
        result = "Error: Modulo by zero"
else:
    result = "Invalid operator. Try again."

print("Result:",
      round(result, 3)
      if isinstance(result, float)
      else result)
