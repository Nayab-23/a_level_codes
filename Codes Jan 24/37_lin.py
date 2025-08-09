'''
arr = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

Q. Return the index of 7 from the array
    -Loop over the Array
    -check each element
        -If 7 -> return index
'''

myArr = [-1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
needToFind = 7

# for i in range(len(arr)):
#     if arr[i] == toFind:
#         print(i)
#         break
        
        
def linearSearch(arr, toFind):
    for i in range(len(arr)):
        if arr[i] == toFind:
            return (i)
        # DO NOT NEED A BREAK STATEMENT HERE - FUNCTION ENDS AFTER return

index = linearSearch(myArr, needToFind)
print(index)
