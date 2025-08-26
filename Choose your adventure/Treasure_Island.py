print("Welcome to Treasure Dweeb Island.")
print("Your mission is to find the Dweeb treasure.")
LR = input("Where ya going? Left or Right ").lower()
if LR == "left" or LR == "l":
    SW = input("Swim or Wait ").lower()
    if SW == "wait" or SW == "w":
        door_color =input("Which Door is for you? blue, yellow or red? "
                          "if you misspell it's game over for you.. ").lower()
        if door_color == "blue" or door_color == "b":
            print("Eaten by Beasts, ouch\nGame Over")
        elif door_color == "red" or door_color == "r":
            print("Burned by Fire, kinda cool\nGame Over")
        elif door_color == "yellow" or door_color == "y":
            print("You Win! You're a full Dweeb!")
        else:
            print("you misspell, game over")
    else:
        print("Attacked by a fish lol\nGame over")
else:
    print("Fell into a hole, lame\nGame over")
