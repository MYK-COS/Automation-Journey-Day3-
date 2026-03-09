# Nesting Conditionals
# if-else
# if>if>if
# if>if>if-else
# if-elif-else
print('\n')

ticketPrice = 0

# code here
print('Welcome back, to the rollercoaster ride')
print('Let me get your ticket, but first some needed questions \n')

riderName = input('What is your name? ')
riderHeight = int(input('What is your height in cm: '))
riderAge = int(input('What is your age: '))


if riderHeight >= 120:
    if riderAge >18:
        print('\nHey '+ riderName.capitalize()+' ,that would be $12 for the ticket')
        ticketPrice = 12
    elif riderAge >= 12 and riderAge <= 18:
        print('\nHey '+riderName.capitalize()+' ,that would be $7 for the ticket')
        ticketPrice = 7
    else:
        print('\nHey '+riderName.capitalize()+' ,that would be $5 for the ticket')
        ticketPrice = 5

    addPhoto = input('Do you need a photo [Y]Yes or [N]No: ')
    if addPhoto.lower() == 'y':
        ticketPrice+=3
    
    print('\nThank you '+riderName.capitalize()  +', the total price of your ticket is: $'+str(ticketPrice))

else:
    print('\nI am sorry '+riderName.capitalize()+' ,you can not be allowed for this particular ride, due to safety reasons.')

print('\n')