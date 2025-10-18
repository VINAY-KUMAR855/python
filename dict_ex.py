# Concession stand program
menu= {"apple":10,
       "banana":20,
       "grapes":12.5,
       "mango":15,
       "guava":20}

cart= []
total=0

print("------MENU-------")
for key,value in menu.items():
    print(f"{key:10}:${value}")
print("---------------")

while True:
    food=input("select an item (q to quit): ").lower()
    if food=="q":
        break
    elif food not in menu:
        print(f"{food} is not available")
    else:
        cart.append(food)
        total += menu.get(food)

print("-------YOUR ORDER------")
for i in cart:
    print(i,end=" ")
print()
print(f"Total is :${total}")


