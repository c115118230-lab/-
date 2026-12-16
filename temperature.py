def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

def celsius_to_kelvin(celsius):
    return celsius + 273.15

def kelvin_to_celsius(kelvin):
    return kelvin - 273.15


print("=== Temperature Converter ===")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")
print("3. Celsius to Kelvin")
print("4. Kelvin to Celsius")

choice = input("Choose conversion (1-4): ")
temperature = float(input("Enter temperature: "))

if choice == "1":
    result = celsius_to_fahrenheit(temperature)
elif choice == "2":
    result = fahrenheit_to_celsius(temperature)
elif choice == "3":
    result = celsius_to_kelvin(temperature)
elif choice == "4":
    result = kelvin_to_celsius(temperature)
else:
    print("Invalid choice!")
    exit()

print("Conversion result:", round(result, 2))
