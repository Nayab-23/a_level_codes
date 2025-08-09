lenStack = 1
Names = [""] * lenStack

# stackpointer represents the first empty space within a stack
stackpointer = 0

'''
A stack follows FILO

""      #4
""
""
""      #1      <- SP
"Gul"      #0  
'''


# Adding a value to a stack
def Push(data):
    global stackpointer
    global Names
    
    if stackpointer >= lenStack:
        print("Stack is full")
    else:
        Names[stackpointer] = data
        stackpointer += 1
        
# Removing a value from stack
# Rmmbr since we do not have the liberty to choose where we're popping from or what we're popping
# Therefore, we do not pass a parameter to the pop function
# It simply removes from the top
def Pop():
    global stackpointer
    global Names
    
    if stackpointer == 0:
        print("de Stack iz alr empty homie")
    else:
        popped = Names[(stackpointer-1)]
        print(popped)
        Names[(stackpointer-1)] = ""
        stackpointer -= 1
        
flag = True

while flag:
    theInp = input("Enter a to push, b to pop, c to print stack state (or exit to quit): ")
    if theInp == "exit":
        inputFlag = False
    elif theInp == "a":
        val = input("Enter the value to push: ")
        Push(val)
    elif theInp == "b":
        Pop()
    elif theInp == "c":
        print(Names)
        print("SP: ", stackpointer)
    elif theInp == "exit":
        inputFlag = False