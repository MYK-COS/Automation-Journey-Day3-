# Pizza Order Delivery Challange
# greetings: welcome to python pizza order delivery 
# input the size of pizza to order ? [S]Small:$15 [M]Medium:$20 [L]Large:$25
# ask if customer wants pepperon? [Y]Yes:($2 small)($3 medium/large) [N]No  
# ask if customer wants extra cheese? [Y]Yes:$1 [N]No
# Calculate the total bill of the user


print('\n')

pizzaCost = 0

# code here
print('Welcome to [PY] Pizza Delivery\n')

customerName = input('What is your name? ')
pizzaSize = input('What pizza size are you going to order? [S]Small:($15) or [M]Medium:($20) or [L]Large:($25): ')
addPepperoni = input('Do you want to add pepporoni? [Y]Yes: ($2 small) and ($3 medium/large) or [N]No: ')
addExtraCheese = input('Do you want to have extra cheese? [Y]Yes:($1) or [N]No: ')

print('\n')
if pizzaSize.lower() == 's':
    pizzaCost = 15
    print('Pizza size: SMALL')
elif pizzaSize.lower() == 'm':
    pizzaCost = 20
    print('Pizza size: MEDIUM')
elif pizzaSize.lower() == 'l':
    pizzaCost = 25
    print('Pizza size: LARGE')
else:
    print('[ERROR]: You have not choosen a pizza size...')
    
if pizzaCost != 0:
    if addPepperoni.lower() == 'y':
        if pizzaSize.lower() == 's':
            pizzaCost += 2
        else:
            pizzaCost +=3
            print('Adding pepperoni...')
    else:
        print('No Pepperoni for this order.')

if pizzaCost != 0:
    if addExtraCheese.lower() == 'y':
        pizzaCost += 1
        print('Adding extra cheese...')
    else:
        print('')
if pizzaCost != 0:
    print('\nHey '+customerName.capitalize()+', your total bill is: $'+str(pizzaCost))
else: 
    print('\nHey '+customerName.capitalize()+', there is an error from you input. Please check and order again.')

print('\n')
