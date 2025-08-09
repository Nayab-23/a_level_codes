'''
- Bubble sort always compares element i with i+1
    we start with len(arr)-1 comparisons
    1 less comparison on each subsequent iteration
- Swaps if out of place


- in one iteration over the array, we fix the position of ONE elem
    [10, 8, 2]    
    [8, 2, 10]
    
1. Iterate over the array
2. Iterate over the array again
    Nested Loop
    
    
Outer_Iterate Over array again
{
    Inner_loop Iterate over the array
}


How does the outer loop know hwen to stop
    As soon as there are no more swaps in the array -> we know
    it is sorted
'''

# How to swap in Python
# a = 10
# b = 77
'''
I want to store 77 in a and 10 in b
a = b   -> a =77
BUT NOW
b is also 77    -> 10 is lost forever

We essentially make a copy of one of the variables, to use later
'''

# temp = a
# a = b
# b = temp

def swap(a, b):
    temp = a
    a = b
    b = temp
    return a, b

arr = [5, 9, 6, 3, 7, 2, 99, 420, 53]
    #   0 1  2  3  4   5  6   7    8
    # This array of size 9 has max_index 8

def BubbleSort(arr):
    boundry = len(arr)-1
    anySwap = False 
    
    while not anySwap:
        anySwap = True 
        for i in range(boundry):
            if arr[i]>arr[i+1]:
                arr[i], arr[i+1] = swap(arr[i], arr[i+1])
                anySwap = False
        boundry -= 1
        

