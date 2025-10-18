#shopping cart program using data types

foods = []
prices = []
total = 0

while True:
    food = input("Enter a food to buy (q to quit): ")
    if food.lower()=="q":
        break
    else:
        price = float(input("Enter the price of {food}: $"))
        foods.append(food)
        prices.append(price)
       
print("------YOUR CARK-------")

for i in foods:
    print(i,end=" ")

for i in prices:
    total += i
print()
print(f"Your total is: ${total}")
    