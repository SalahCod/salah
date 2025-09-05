# compound interest calculator   حساب الفائده المركبة السنويه
# A= P(1+r/n)^t   المعادله
principal = 0
rate = 0
time = 0


while True:
    principal = float(input("Enter the principal amount :  "))
    if principal < 0:
        print("principal can't be less than zero ")
    break
while True:
    rate = float(input("Enter the interest rate :  "))
    if rate < 0:
        print("rate interest can't be less than  zero ")
    break
while True:
    time = int(input("Enter the time (year/s) :  "))
    if time < 0:
        print("period of time can't be less than  zero ")
    break

total = principal * pow((1+rate/100), time)
print(f" the balance after {time} year/s : ${total:.2f}")
