# Remember to ALWAYS store teh user input inside a variable

# name = input("Please enter your name: ")
# Whatever I write inside the brackets will appear to the user as an input prompt

"PYTHON INPUTS EVERYTHING AS A STRING"

age = float (input("Please enter your age: "))
print(age)
# To fix this, we habe two two methods:
# 1. I can define the type of the input I want from the user
#       this int will essentially change the datatype of input to int
#       NOW THE USER CAN ONLU ENTER AN INTEGER - NOT EVEN A DECIMAL NUMBER
#       BE careful while chosing this method, it is v beneficial but only at the right place
#       For decimal numbers, we use float. If I don't add decimal while storing a floating pt
#       the compiler will automatically add one
# 2. I can write eval
#       It automatically evaluates the input and stores it as the correct numeric datatype

"eval/float/int are all written at the same place"
'''
Advice = Use explicit declerations of int/float
'''