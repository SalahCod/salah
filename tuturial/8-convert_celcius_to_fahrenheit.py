# convert_celsius_to_fahrenheit


unit = input("Is temp in celsius or fahrenheit? (C/F): ").strip().upper()
temp = float(input("Enter the temperature : "))

if unit == "C":
    temp = round((temp * 9) / 5 + 32, 2)
    print(f"the temperature in fahrenheit is : {temp}°F ")
elif unit == "F":
    temp = round((temp - 32) * 5 / 9, 2)
    print(f"the temperature in celsius is : {temp}°C ")
else:
    print(" wrong data entry ")
