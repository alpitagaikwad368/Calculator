history = []

print("Calculator")
while True:
    try:
        num1 = float(input("\nEnter first number: "))
        num2 = float(input("Enter second number: "))
        op = input("Choose operator (+, -, *, /): ")
       
        if op == '+':
            result = num1 + num2
        elif op == '-':
            result = num1 - num2
        elif op == '*':
            result = num1 * num2
        elif op == '/':
            result = "Cannot divide by zero" if num2 == 0 else num1 / num2
        else:
            result = "Invalid operator"

        print("Calculation:")
        print(f"{num1} {op} {num2} = {result}")
        
        output = f"{num1} {op} {num2} = {result}"
        print("Result:", result)

        history.append(output)

    except:
        print("Invalid input!")

    again = input("\nDo another calculation? (yes/no): ").lower()
    if again != 'yes':
        print("Done")
        break