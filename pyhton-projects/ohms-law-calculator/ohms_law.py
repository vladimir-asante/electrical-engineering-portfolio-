
# ==========================================
# ELECTRICAL ENGINEERING CALCULATOR
# Version 5.0
# ==========================================

history = []

while True:

    print("\n================================")
    print(" ELECTRICAL ENGINEERING CALCULATOR")
    print("================================")

    print("1. Calculate Current")
    print("2. Calculate Voltage")
    print("3. Calculate Resistance")
    print("4. Calculate Power")
    print("5. View Calculation History")
    print("6. Exit")

    choice = input("\nChoose an option (1-6): ")

    try:

        if choice == "1":
            voltage = float(input("Enter voltage (V): "))
            resistance = float(input("Enter resistance (Ohms): "))

            if voltage < 0 or resistance < 0:
                print("Error: Enter non-negative values.")
            elif resistance == 0:
                print("Error: Resistance cannot be zero.")
            else:
                current = voltage / resistance
                result = f"Current = {current:.2f} A"
                print(result)
                history.append(result)

        elif choice == "2":
            current = float(input("Enter current (A): "))
            resistance = float(input("Enter resistance (Ohms): "))

            if current < 0 or resistance < 0:
                print("Error: Enter non-negative values.")
            else:
                voltage = current * resistance
                result = f"Voltage = {voltage:.2f} V"
                print(result)
                history.append(result)

        elif choice == "3":
            voltage = float(input("Enter voltage (V): "))
            current = float(input("Enter current (A): "))

            if voltage < 0 or current < 0:
                print("Error: Enter non-negative values.")
            elif current == 0:
                print("Error: Current cannot be zero.")
            else:
                resistance = voltage / current
                result = f"Resistance = {resistance:.2f} Ohms"
                print(result)
                history.append(result)

        elif choice == "4":
            voltage = float(input("Enter voltage (V): "))
            current = float(input("Enter current (A): "))

            if voltage < 0 or current < 0:
                print("Error: Enter non-negative values.")
            else:
                power = voltage * current
                result = f"Power = {power:.2f} W"
                print(result)
                history.append(result)

        elif choice == "5":
            print("\n===== CALCULATION HISTORY =====")

            if len(history) == 0:
                print("No calculations yet.")
            else:
                for item in history:
                    print(item)

        elif choice == "6":
            print("Thank you for using the calculator!")
            break

        else:
            print("Invalid choice. Select 1-6.")

    except ValueError:
        print("Error: Please enter valid numbers.")
