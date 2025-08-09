class Node():
    def __init__(self, data, nextPointer):
        self.data = data
        self.nextPointer = nextPointer
        
'''
Write a code of a main program that declares a 1D array of type node with identifier LinkedList
and initialise it with data as follows: *refer to the picture*
'''

# THE DATA HERE IS NOT IN THE ORDER OF THE IMAGE AS I HAD TO PROVE A POINT ;)
linkedList = [Node(5, 4), Node(6, 7), Node(1, 1),  Node(7, -1), Node(2, 2), Node(0, 6), Node(0, 8), Node(56, 3), Node(0, 9), Node(0, -1)]
# All i've done so far is declare 10 items in my array

# We need to look for the first node
# The first node will always have 1 as the next pointer
headpointer =  2



# Any node that is storing 0 as data is empty
# We need to look for the first (lowest) empty node
#       -1 is actually teh last node in a LL bcz on Python -1 is used to rep NULL ptr
currPtr = 5

'''
Create the func addNode() which takes LL and pointers as parameters and takes input of data to be added , adds in
the next free space or returns false if no empty nodes
'''

def addNode(linkedList, currPtr, data):
    if currPtr > 9 or currPtr < 0:
        print("List is full")
        return False
    
    # Create a new node with the user's data
    # The next pointer of the new node will be Null for now
    newNode = Node(data, -1)
    
    # Insert this node in the LL
    nextPtr = linkedList[currPtr].nextPointer
    newNode.nextPointer = nextPtr
    linkedList[currPtr] = newNode
    currPtr += 1
    

# Searching in a LL
def searchElement(headPointer, target):
    global linkedList
    
    curr = headPointer
    # I need to iterate over the entire LL
    
    while curr != -1:
        if linkedList[curr].data == target:
            print(f"Found your target element at index {curr}")
            return curr
        else:
            curr = linkedList[curr].nextPointer
    
    return -1


# A function to output all elements of a linked list

def outputNodes(headPointer):
    global linkedList
    curr = headPointer
    
    while curr != -1:
        print(linkedList[curr].data)
        curr = linkedList[curr].nextPointer