
# choose your own adventure

print('''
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
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;         `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/______/
''')

# code here

print('\n')
print('Welcome to [Treasure Island]')
print('Your mission is to find the treasure.\n')

gamerName = input('Enter your name? ')
print('Hey '+gamerName.capitalize()+'! Let us start with the adventure.\n')

print('You are on the first split path,choose your path:')
firstGate = input('Type [L]Left or [R]Right: ')

if firstGate.lower()=='l':
    print('\nYou are safe. Let us continue with the adventure.')
    secondGate = input('There is water. Type [S]Swim or [W]Wait: ')
    if secondGate.lower() == 's':
        print('\nYou are attacked by TROUT. GAME OVER!\n')
    elif secondGate.lower() == 'w':
        print('\nWise choice.. if in doubt, weigh this over and wait - does not hurt to check options.\n')
        thirdGate = input('End of the chase.. Choose the right door.. Type [Y]Yellow [B]Blue or [R]Red: ')
        if thirdGate.lower() == 'y':
            print('\nCongratulations!!! '+gamerName.capitalize()+', you have survive this adventure!')
        elif thirdGate.lower() == 'b':
            print('\nMONSTERS! GAME OVER!\n')
        elif thirdGate.lower() == 'r':
            print('\nFIRE! GAME OVER!\n')
        else:
            print('\nYou have choose neither of the choices, you have FAILED and sent to the VOID.\n')
    else:
        print('\nYou have choose neither of the choices, you have FAILED and sent to the VOID.\n')
elif firstGate.lower() =='r':
    print('\nYou have FAILED. Fall into a hole. GAME Over!\n')
else:
    print('\nYou have choose neither of the path, you have FAILED and sent to the VOID.\n')

print('\n')