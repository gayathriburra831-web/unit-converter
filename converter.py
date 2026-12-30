def km_to_miles(km):
    return km * 0.621371


def miles_to_km(miles):
    return miles * 1.609344


def kg_to_pounds(kg):
    return kg * 2.2046226218


def pounds_to_kg(pounds):
    return pounds * 0.45359237


def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9


while True:
    print("\n--- Unit Converter ---")
    print("1. Kilometres to Miles")
    print("2. Miles to Kilometres")
    print("3. Kilograms to Pounds")
    print("4. Pounds to Kilograms")
    print("5. Celsius to Fahrenheit")
    print("6. Fahrenheit to Celsius")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "7":
        print("Thank you!")
        break

    if choice not in ("1", "2", "3", "4", "5", "6"):
        print("Invalid choice. Try again.")
        continue

    try:
        value = float(input("Enter the value: "))
    except ValueError:
        print("Invalid input. Enter a number.")
        continue

    if choice in ("1", "2", "3", "4") and value < 0:
        print("Value cannot be negative.")
        continue

    if choice == "1":
        result = km_to_miles(value)
        unit = "miles"

    elif choice == "2":
        result = miles_to_km(value)
        unit = "km"

    elif choice == "3":
        result = kg_to_pounds(value)
        unit = "pounds"

    elif choice == "4":
        result = pounds_to_kg(value)
        unit = "kg"

    elif choice == "5":
        result = celsius_to_fahrenheit(value)
        unit = "Fahrenheit"

    elif choice == "6":
        result = fahrenheit_to_celsius(value)
        unit = "Celsius"

    print(f"Result: {result:.2f} {unit}")