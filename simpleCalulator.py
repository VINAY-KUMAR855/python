#Python calculator

operator=input("Enter operator (+ - * / ): ")
a=float(input("Enter first value: "))
b=float(input("Enter second value: "))

if operator=="+":
    result=a+b
    print(round(result, 3))
elif operator=="-":
    result=a-b
    print(round(result,3))
elif operator=="*":
    result=a*b
    print(round(result, 3))
elif operator=="/":
    result=a/b
    print(round(result, 3))
else:
    print(f"{operator} is not valid operator")