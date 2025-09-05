
# print(help(str))
# validate user input according to these rolls :
# username is no more than 10 characters
# username must not contain spaces
# username must not contain numbers/digits

username = input(" Enter you'r username : ")

if len(username) > 10:
    print("you'r username can't be more than 10 characters ")
elif username.find(" "):
    print("username must not contain spaces")
elif not username.isalpha():
    print("username must not contain numbers/digits")
else:
    print(f" welcome  {username}")
