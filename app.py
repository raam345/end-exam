def addition(number1, number2):
    return number1 + number2


def subtraction(number1, number2):
    return number1 - number2


def main():
    print("Simple Calculator")
    print("1. Addition")
    print("2. Subtraction")
    choice = input("Choose an operation (1 or 2): ").strip()

    if choice == "1":
        number1 = float(input("Enter the first number: "))
        number2 = float(input("Enter the second number: "))
        print("Result:", addition(number1, number2))
    elif choice == "2":
        number1 = float(input("Enter the first number: "))
        number2 = float(input("Enter the second number: "))
        print("Result:", subtraction(number1, number2))
    else:
        print("Invalid choice. Please choose 1 or 2.")


if __name__ == "__main__":
    main()
