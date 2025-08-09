'''
f(x) = 5x + 2
we have a function named f that takes a single input
f will take the input and add 1 to it
    f(x) is just like a template, we can replace x with 
    anything -> anything that is in the DOMAIN of f(x)
    
f(2)    
->5(2)+2
->12


shera(x, y) = xy + 5x + 2y
    This is a function that takes 2 inputs

shera(2, 3)
    The inputs are always passed in order -> x = 2 and y = 3

(x)(3) + 5(2) + 2(3)
=22


1) Define a function (create a template)
2) Pass values to the funtion
    values are passed in order of definition


in maths a function will always return a value
IN PROGRAMMING A FUNCTION MIGHT NOT RETURN A VALUE
INSTEAD IT WOULD "DO" smth
    These functions are called void functions


In maths, we always need to give inputs to a funtion
IN CS, NOT ALL FUNCTIONS NEED AN INPUT
'''

def basicPrinter():
    print("Shera wafadaar hai")
# The above func is a void func and odes not take any input

basicPrinter()


# A void func, that does take an input parameter


def yourName(name):
    print(name)
    
# IT IS MY RESP, AS A ROGRAMER TO MAKE SURE THE FUNCTION HGETS THE CORRECT INPT
"I need to abide by the domain"
yourName("Gul")



# A non void func that takes an input
# def plusOne(num):
#     x = num + 1
#     return x


def plusOne(num):
    return num + 1

"Both the above mentioned methods are correct"


"When a func is returning smth, store the returned value in a variable"
age = plusOne(5)
print(age)


'''
I want to create a user greeting function
    -Prompt the user to enter their name
        -Of the user enters "exit" -> print bye bye and exit
        -User can keep entering different names and you need to greet the user

'''
# def greeting():
#     while True:
#         name = input("Please enter your name, or enter exit to quit: ")
#         if name == "exit":
#             print("Bye Bye!")
#             break
#         else:
#             print(f"Hello {name}")



def greeting():
    name = ""
    while name != "exit":
        name = input("Please enter your name, or enter exit to quit: ")
        if name == "exit":
            print("Bye Bye!")
            # break
        else:
            print(f"Hello {name}")

greeting()