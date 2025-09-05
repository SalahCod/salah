# Logical operator  = evaluate multiple conditions ( or, and, not)
#                or = at least one condition must be true
#                and = both conditions must be true
#                not = inverts the condition ( not false == true / not true == false)

# ut door party

temp = 20
is_raining = False

if temp > 25 or temp < 0 or is_raining:
    print(" the party is canceled   ")
else:
    print("our part is on the time ")
