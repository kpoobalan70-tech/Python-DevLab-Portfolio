"""Interactive Calculator & Unit Converter
Run: python main.py
"""
def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def calculator():
    print("\n--- Calculator ---")
    a = get_number("First number: ")
    op = input("Operation (+, -, *, /): ").strip()
    b = get_number("Second number: ")
    if op == "+": result = a + b
    elif op == "-": result = a - b
    elif op == "*": result = a * b
    elif op == "/":
        if b == 0:
            print("Cannot divide by zero.")
            return
        result = a / b
    else:
        print("Invalid operation.")
        return
    print("Result:", result)

def unit_converter():
    print("\n--- Unit Converter ---")
    print("1. Kilometres to miles")
    print("2. Miles to kilometres")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    choice = input("Choose (1-4): ").strip()
    value = get_number("Enter value: ")
    conversions = {
        "1": (value * 0.621371, "miles"),
        "2": (value / 0.621371, "kilometres"),
        "3": (value * 9 / 5 + 32, "Fahrenheit"),
        "4": ((value - 32) * 5 / 9, "Celsius")
    }
    if choice in conversions:
        answer, unit = conversions[choice]
        print(f"Converted value: {answer:.2f} {unit}")
    else:
        print("Invalid choice.")

def main():
    while True:
        print("\n===== INTERACTIVE CALCULATOR & UNIT CONVERTER =====")
        print("1. Calculator\n2. Unit converter\n3. Exit")
        choice = input("Enter choice: ").strip()
        if choice == "1": calculator()
        elif choice == "2": unit_converter()
        elif choice == "3":
            print("Thank you!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
