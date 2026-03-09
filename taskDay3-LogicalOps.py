
# logical oprerators
# A and B
# A or B
# not A

# "and" truth table
# A B Res
# 0 0 0
# 1 0 0
# 0 1 0
# 1 1 1

# true = 1
# false = 0

# "or" truth table
# A B Res
# 0 0 0
# 1 0 1
# 0 1 1
# 1 1 1

# "not" is a in invert value of 
# if A is 1
#   then not A is 0
# if A is 0
#   then not A is 1

print('\n')

# code here
# modify the ticketing application

print('Welcome to the roller ticketing system')

riderName = input('What is your name? ')
riderAge = int(input('What is your age? '))
riderHeight = int(input('What is your height in [CM]? '))
wantAddPhotos = False
ticketPrice = 0

if riderHeight >= 120:
    if riderAge < 12:
        ticketPrice = 5
    elif 12 <= riderAge <= 18:
        ticketPrice = 7
    elif riderAge > 18 and riderAge < 45:
        ticketPrice = 12
    else:
        ticketPrice = 0

    wantAddPhotos = (input('What photos? [Y]YES or [N]NO: '))
    if wantAddPhotos.lower() == 'y':
        ticketPrice += 3
    
    print('\n[NOTIFICATION]:')
    print('Thanks '+riderName)
    print('Your total ticket price is: '+ str(ticketPrice))
else:
    print('\n[NOTIFICATION]:')
    print('I am truly sorry '+riderName.capitalize()+' due to safety reasons, you are not eligible for this ride. You can try other rides in the park. Thanks.')


print('\n')

