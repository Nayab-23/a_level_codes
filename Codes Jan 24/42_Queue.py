'''
Follow the first in first out principle

Q. Make a Queue of names of 5 students
'''

# initially, the Queue will be empty


lenQueue = 5
Names = [""] * lenQueue


Headpointer = -1
# Usually represents the first free space in a Queue (This can also rep the last element)
Tailpointer = 0

'''
          -1     0      1       2       3       4
Names =         [""     ""      ""      ""      ""]
         HEAD    Tail
         
         
A queue has 2 methods:
    Enqueue: Add element at the end of the queue if there is an empty space
    Dequeue: Remove element from the start of the queue (if there exists an element)
'''


def Enqueue(data):
    global Headpointer
    global Tailpointer
    global Names
    # IMP CONDITION: There should be space in the queue
    if Tailpointer < lenQueue:
        Names[Tailpointer] = data
        # For the first insertion, Tail and Head pointer are BOTH incremneted
        Tailpointer += 1
        if Headpointer == -1:
            Headpointer = 0
        # Headpointer = 0
    else:
        print("The Queue is full :/")
        
'''
          -1     0          1                2          3       4
Names =         ["Zoha"     "Harris"      "Umais"      ""      ""]
                  HEAD                                 Tail
'''



# Dequeue
'''
          -1     0          1                2          3       4
Names =         ["Zoha"     "Harris"      "Umais"      ""      ""]
                                                    HEAD|Tail
'''

def Dequeue():
    global Headpointer
    global Tailpointer
    global Names
    
    if Headpointer == -1:
        print("The Queue is empty :/")
    else:
        dequeued = Names[Headpointer]
        Names[Headpointer] = ""
        print(dequeued)
        Headpointer += 1
        
    if Headpointer == Tailpointer:
        Headpointer = -1
        Tailpointer = 0



flag = True

while flag:
    inp = input("Enter command: ")
    if inp == "exit":
        flag = False
    elif inp == "a":
        data = input("Pls input data to enqueue: ")
        Enqueue(data)
    elif inp == "b":
        print(Names)
        print("HP: ", Headpointer)
        print("TP: ", Tailpointer)
        
    elif inp == "c":
        Dequeue()