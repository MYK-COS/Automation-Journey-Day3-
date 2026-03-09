# BMI with interpretations
#   ask name
#   pounds or in kilos
#   display current BMI
#   display interpretation
#   
# BMI normally uses kilograms, so pounds will be converted to kilograms  
# 1 lbs  =  0.45359237 kg
# BMI = (lbs * 0.45359237) / meters
# 1 meter = feet * 0.3048 , incase height is in feet
# BMI = (kgs) / meter 


print('\n')

clientWeight = 0
poundToKiloConst = 0.45359237
feetToMeterConst = 0.3048
clientBMIIndicator = 'none'
# code here
print('BMICal Interpreter\n')
clientName = input('What is your name? ')

print('\nPress the choice accordingly. Height in pounds[1] or in kilos[2]')
weightUnitChoice = int(input('Enter preferred unit measure of weight: '))
if weightUnitChoice == 1:
    clientWeight = (float(input('Enter your weight in pounds[lbs]: ')))*poundToKiloConst
elif weightUnitChoice == 2:
    clientWeight = float(input('Enter your weight in kilos[kgs]: '))
else:
    print('Entered invalid choice, assuming value in kilos')
    clientWeight = float(input('Enter your weight in pounds[lbs]: '))

print('\nPress the choice accordingly. HEIGHT in meter[1] or in feet[2]')
heightUnitChoice = int(input('Enter preferred unit measure of height: '))
if heightUnitChoice == 1:
    clientHeight = float(input('Enter your height in meters: '))
elif heightUnitChoice == 2:
    clientHeight = ((float(input('Enter your height in feet: '))) * feetToMeterConst)**2
else:
    print('Entered invalid choice, assuming value in kilos')
    clientHeight = float(input('Enter your height in meters: '))

clientBMI = float(clientWeight / clientHeight)

# BMI classification
if clientBMI< 18.5:
    clientBMIIndicator = "Underweight"
elif clientBMI >= 18.5 and clientBMI <= 24.9:
    clientBMIIndicator = "Normal weight"
elif clientBMI >= 25 and clientBMI <= 29.9:
    clientBMIIndicator = "Overweight"
elif clientBMI >= 30 and clientBMI <= 34.9:
    clientBMIIndicator = "Obesity Class 1"
elif clientBMI >=35 and clientBMI <= 39.9:
    clientBMIIndicator = "Obesity Class II"
else: # 40 and above
    clientBMIIndicator = "Obesity Class III (Severe/Morbid Obesity)"

print('\nHey '+clientName.capitalize()+' your BMI is: '+ str(clientBMI)+' classification: '+clientBMIIndicator)


print('\n')