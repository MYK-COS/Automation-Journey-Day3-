# Roller Coaster ticketing

print('\n')

# code here

print('Welcome to the rollercoast ride. Let me get you some tickets, but first some questions?')
print('\n')

riderName = input('What is your name: ')
riderHeight = int(input('What is your height in cm: '))

if riderHeight >= 120:
    print('Here is your ticket '+riderName.capitalize()+ '. Enjoy the ride.')
else:
    print('I am sorry '+ riderName.capitalize()+', your are not safe for this ride, due to height restriction.')

print('\n')