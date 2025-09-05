import datetime

def length_converter():
    print("\n--- Length Converter ---")
    print("1. Kilometers → Miles")
    print("2. Miles → Kilometers")
    choice = input("Choose (1/2): ")
    value = float(input("Enter value: "))

    if choice == "1":
        result = value * 0.621371
        print(f"{value} km = {result:.2f} miles")
        return f"{value} km = {result:.2f} miles"
    elif choice == "2":
        result = value / 0.621371
        print(f"{value} miles = {result:.2f} km")
        return f"{value} miles = {result:.2f} km"

def weight_converter():
    print("\n--- Weight Converter ---")
    print("1. Kilograms → Pounds")
    print("2. Pounds → Kilograms")
    choice = input("Choose (1/2): ")
    value = float(input("Enter value: "))

    if choice == "1":
        result = value * 2.20462
        print(f"{value} kg = {result:.2f} lbs")
        return f"{value} kg = {result:.2f} lbs"
    elif choice == "2":
        result = value / 2.20462
        print(f"{value} lbs = {result:.2f} kg")
        return f"{value} lbs = {result:.2f} kg"

def temperature_converter():
    print("\n--- Temperature Converter ---")
    print("1. Celsius → Fahrenheit")
    print("2. Fahrenheit → Celsius")
    choice = input("Choose (1/2): ")
    value = float(input("Enter value: "))

    if choice == "1":
        result = (value * 9/5) + 32
        print(f"{value}°C = {result:.2f}°F")
        return f"{value}°C = {result:.2f}°F"
    elif choice == "2":
        result = (value - 32) * 5/9
        print(f"{value}°F = {result:.2f}°C")
        return f"{value}°F = {result:.2f}°C"

def currency_converter():
    print("\n--- Currency Converter (Static Rate) ---")
    print("1. ZAR → USD")
    print("2. USD → ZAR")
    choice = input("Choose (1/2): ")
    value = float(input("Enter value: "))

    rate = 18.5

    if choice == "1":
        result = value / rate
        print(f"R{value:.2f} = ${result:.2f}")
        return f"R{value:.2f} = ${result:.2f}"
    elif choice == "2":
        result = value * rate
        print(f"${value:.2f} = R{result:.2f}")
        return f"${value:.2f} = R{result:.2f}"

def save_history(conversion):
    with open("conversions.txt", "a") as file:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{timestamp}] {conversion}\n")

def main():
    while True:
        print("\n=== Unit Converter App ===")
        print("1. Length")
        print("2. Weight")
        print("3. Temperature")
        print("4. Currency (ZAR/USD)")
        print("5. Exit")

        choice = input("Choose a converter: ")

        if choice == "1":
            result = length_converter()
        elif choice == "2":
            result = weight_converter()
        elif choice == "3":
            result = temperature_converter()
        elif choice == "4":
            result = currency_converter()
        elif choice == "5":
            print("Goodbye! ")
            break
        else:
            print("Invalid choice, try again.")
            continue

        if result:
            save_history(result)

if __name__ == "__main__":
    main()
