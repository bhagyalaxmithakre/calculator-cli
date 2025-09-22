def calculator():

    print("Available operations: add, sub, mul, div, exit")

    while True:
        operation = input("\nEnter operation: ").strip().lower()

        if operation == "exit":
            print("Exiting calculator")
            break

        if operation not in ["add", "sub", "mul", "div"]:
            print("Invalid operation!")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Please enter valid numbers.")
            continue

        if operation == "add":
            result = num1 + num2
        elif operation == "sub":
            result = num1 - num2
        elif operation == "mul":
            result = num1 * num2
        elif operation == "div":
            if num2 == 0:
                print(" Division by zero is not allowed!")
                continue
            result = num1 / num2

        print(f" Result: {result}")


if __name__ == "__main__":
    calculator()
