'user enters 5 different integers, display the largest'

# using loops will be a smart approach
"Yes, because the task is repititive - we just need to take inputs and compare"
# use a while loop
# use a for loop
"I prefer a for loop -> a for loop is count controlled and i know how mnay iterations are needed"
# initialise a variable max
# A variable initialise to zero
"Everyone agrees this shoudl be zero"
'''
I set to zero becauseI know that any input is going to be greater than zero
'''
# Need to take usr inp and store it in a variable


max = 0
for i in range(5):
    user_input = int(input("Please enter the number you wish to compare: "))
    if user_input > max:
         max = user_input
         
print(f"The largest number you have inputted is {max}.")




max = -9999999999999999999999
for i in range(5):
    user_input = int(input("Please enter the number you wish to compare: "))
    if user_input > max:
         max = user_input
         
print(f"The largest number you have inputted is {max}.")



max = int(input("Please enter the number you wish to compare: "))

for i in range(4):
    user_input = int(input("Please enter the number you wish to compare: "))
    if user_input > max:
         max = user_input
         
print(f"The largest number you have inputted is {max}.")



'''
infinite calculator
Support for 5 functions - + * / ^
Minimum of two Integers can be operated upon
    do not have to be single digit integers
'''