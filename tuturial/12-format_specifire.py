# format specifiers  = {:flags} format a value based on what flags are inserted
#  .(number)f  = round to that decimal places (fixed point)
#  :(number)   = allocate that many spaces
#  :03         = allocate and zero pad that many specs
#  :<          = left justify
#  :>          = right justify
#  :^          = center align
#  :+          = use a plus sign to indicate positive value
#  :=          = place sign to leftmost position
#  :           = insert a space before positive numbers
#  :,          = comma separator

num1 = 3005.5678
num2 = -12.589
num3 = 985.1258

print(f" price 1 is :${num1:+10,.2f}")
print(f" price 2 is :${num2:^10,.2f}")
print(f" price 3 is :${num3:<10.2f}")
