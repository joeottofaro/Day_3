print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.\n")

player_choice = input("You come to a fork in the road. Will you go Left or Right ? ").lower()

if player_choice == "left":
    player_choice = input("You find yourself at a small lake do you swim or wait ? ").lower()
    if player_choice == "wait":
        player_choice = input('A boat has arrived and takes you to a small island with 3 doors.'
                              'Red Yellow Blue. Which do you pick ?').lower()
        if player_choice == "red":
            print("Burned by fire GAME OVER")
        elif player_choice == "blue":
            print("Killed by a monster GAME OVER")
        elif player_choice == "yellow":
            print("You found the treasure! You Win")
        else:
            print("GAME OVER")
    else:
        print("You get attacked by shark GAME OVER")
else:
    print("You fell into a hole. GAME OVER")
