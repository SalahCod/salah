# if_statement_with_input
name = str(input(" what's your name : "))
age = int(input(" what's your age : "))
gpa = float(input(" what's your gpa : "))
is_employee = False
print(f" i'am  {name} , i'm {age} years old, my gpa is : {gpa} ")

if name == "salah" and age == 45:
    print(f" welcome : {name} its nice to see you again . ")
    print("right information ")
else:
    print(" your not the admin ")
