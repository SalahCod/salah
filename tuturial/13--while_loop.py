# while loop = execute some code WHILE some condition remains true
'''
name = input("enter your name : ")

while name == "":
    print("You didn't enter yor name")
    name = input("enter your name : ")
print(f" welcome {name}")
'''
food = input(" you like to eat (press q to exit): ")

while not food == "q":
    print(f" you like to eat{food}")
    food = input(" you like to eat (press q to exit) : ")
print("ok bye then")
