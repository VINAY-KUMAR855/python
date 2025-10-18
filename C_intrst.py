# Python compound interest calculator
principle = 0
rate = 0
time=0

while True:
    principle = float(input("Enter the principle amount: "))
    if principle<0:
        print("principle can't less than zero")
    else:
        break

while True:
    rate = float(input("Enter the intrest rate: "))
    if rate<0:
        print("rate can't less than zero")
    else:
        break

while True:
    time = float(input("Enter the time in years: "))
    if time<0:
        print("time can't less than zero")
    else:
        break


total = principle*(1+rate/100)**time
print(f"Balance after {time} year/s is: {round(total,2)}/-")
