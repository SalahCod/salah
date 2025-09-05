# convert_kilogram_to_pounds


weight = float(input("Enter your weight: "))
unit = input("Is it in kilos or pounds? (K/L): ").strip().upper()
if unit == "K":
    weight = weight * 2.205
    print(f"Your weight is: {round(weight, 2)} lbs.")
elif unit == "L":
    weight = weight / 2.205
    print(f"Your weight is: {round(weight, 2)} kg.")
else:
    print("Invalid unit. Please enter 'K' for kilos or 'L' for pounds.")
