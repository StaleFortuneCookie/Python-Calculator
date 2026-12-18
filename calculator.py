print("Welcome to the Calculator Program!")
while ValueError:      
    try:
        num1 = float(input("Enter the first number: "))
        break
    except ValueError:
        print("Invalid input. Please enter a valid number.")
operator = input("Enter the operator: ")

while operator != '+' and operator != '-' and operator != '*' and operator != '/':
    print("Invalid operator. Enter +, -, *, or /")
    operator = input("Enter the operator: ")
    
while ValueError:
    try:
        num2 = float(input("Enter the second number: "))
        break
    except ValueError:
        print("Invalid input. Please enter a valid number.")

if operator == '+':
    expression = num1 + num2
    print(expression)
elif operator == '-':
    expression = num1 - num2
    print(expression)
elif operator == '*':
    expression = num1 * num2
    print(expression)
elif operator == '/':
    expression = num1 / num2
    print(expression)
