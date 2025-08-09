# eahc node is an array
# 0th index stores left pointer
# 1st index stores data
# 2nd index stores right pointer


ArrayNodes = [[0] * 3 for x in range(20)]

rootPointer = -1
freePointer = 0

def AddNode(data):
    global freePointer
    global rootPointer
    global ArrayNodes
    
    # Do I have free space in my tree?
    if freePointer <= 19:
        ArrayNodes[freePointer][0] = -1
        ArrayNodes[freePointer][1] = data
        ArrayNodes[freePointer][2] = -1
        
        if rootPointer == -1:
            # rootPointer = freePointer
            rootPointer = 0
            
        else:
            placed = False
            currentPointer = rootPointer
            
            while not placed:
                if data < ArrayNodes[currentPointer][1]:
                    # IN the above mentioned czse, we will be travelling to the left child
                    
                    # If no left child
                    if ArrayNodes[currentPointer][0] == -1:
                        # link the current node as the left child
                        ArrayNodes[currentPointer][0] = freePointer
                        placed = True
                    else:
                        currentPointer = ArrayNodes[currentPointer][0]
            freePointer += 1
    else:
        print ("The tree is full :/")