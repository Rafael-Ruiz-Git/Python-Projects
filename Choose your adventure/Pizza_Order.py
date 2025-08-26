print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
price = 0
if size == "S":
    price = 15
    pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
    if pepperoni == "Y":
        price += 2
    if pepperoni == "N":
        price += 0
    extra_cheese = input("Do you want extra cheese? Y or N: ")
    if extra_cheese == "Y":
        price += 1
    if extra_cheese == "N":
        price += 0
    print(f"Your final bill is: ${price}.")

elif size == "M":
    price = 20
    pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
    if pepperoni == "Y":
        price += 3
    if pepperoni == "N":
        price += 0
    extra_cheese = input("Do you want extra cheese? Y or N: ")
    if extra_cheese == "Y":
        price += 1
    if extra_cheese == "N":
        price += 0
    print(f"Your final bill is: ${price}.")

elif size == "L":
    price = 25
    pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
    if pepperoni == "Y":
        price += 3
    if pepperoni == "N":
        price += 0
    extra_cheese = input("Do you want extra cheese? Y or N: ")
    if extra_cheese == "Y":
        price += 1
    if extra_cheese == "N":
        price += 0
    print(f"Your final bill is: ${price}.")

else: print("For size type S, M or L")
