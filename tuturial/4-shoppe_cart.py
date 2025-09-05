# shoppe_cart

item = input("what item would you like to buy ? :  ")
price = float(input(" what is the price ? :  "))
quantity = float(input(" how many item would you like ? : "))
total = price * quantity
print(f" you bought {quantity} x {item}/s")
print(f" you'r total is : ${total}")
