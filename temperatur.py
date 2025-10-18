# Python temperator converter
unit = input("Is temperature in celsius or fahranheit ? (C/F): ")
temp = float(input("Enter temperature: "))

if unit=="C":
    temp=(temp * 9)/5+32
    print(f"The temperature in fahranheit is {round(temp,1)}")
elif unit=="F":
    temp=(temp-32)*5/9
    print(f"The temperature in celsius is {round(temp,1)}")
else:
    print(f"{unit} is an invalid unit of measurment")