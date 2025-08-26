print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age <= 12:
        bill = 5
        print("childs pay $5.")
    elif age <= 18:
        bill = 7
        print("youth pay $7.")
    else:
        print("adult pay $12.")
        bill = 12
    photo = input("You want photo? y for yes n for no.")
    if photo == "y":
         bill +=  3  #esto es lo mismo que bill = bill +3
    print(f"your total bill is ${bill}")
else:
    print("Sorry you have to grow taller before you can ride.")

