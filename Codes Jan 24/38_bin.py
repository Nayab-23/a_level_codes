'''
-I want to get to j
-I take an estimate of where j would be and open that
    1) I might've gotten to I
        undershoot -> Look in the right half of the dict
    2) I might've gotten to J
        BINGO!!
    3) I might've gotten to K
        Look in the left half of the dict

myArr = [-1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
I can see that I have a sorted array, just like dictionaries are sorted
    THEN WHY DO I START FROM THE FIRST INDEX WHEN I KNOW I HAVE TO FIND 
    SMTH gr8er than half
'''
# WE NEED A SORTED ARRAY FOR BINARY SEARCH
# NOTE: // is the operator to divide and round down
'''
myArr = [-1, 0, 1, 2, 3, |4| , 5, 6, 7, 8, 9]
          LB          UB            
MP = 11//2  -> 5
ValOfMp = 4
    is 4>7?
    - No -> Now ik that my ans lies on the rhs of the mid point
'''

def binarySearch(arr, target):
    upperBound = len(arr) - 1 #The last index of the array
    lowerBound = 0
    
    while lowerBound <= upperBound:
        midIndex = (lowerBound + upperBound) // 2
        # Why did I not just do len(Arr)//2
        midVal = arr[midIndex]
        
        if midVal == target:
            return midIndex
        elif midVal > target:
            upperBound = midIndex - 1
        else:
            lowerBound = midIndex + 1
    print("Whoops")
            
myArr = [-1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
needToFind = 77

Index = binarySearch(myArr, needToFind)
print(Index)

        