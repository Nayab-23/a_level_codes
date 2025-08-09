'''
[5, 2, 8, 9, 6, 7]
    Compare an elemnt to the element on its left
    If not sorted, swap
    
- 5 is left-most element
    we cant compare it to anything
    we assume for now that it is sorted

- 2 has an element on its left
    since 5>2
    swap 5 with 2
    
[2, 5, 8, 9, 6, 7]

- 6 also has elements on its left
    6<9 -> swap
        BUT 6 < 8
    
[2, 5, 6, 8, 9, 7]
'''

'''
- Comparisons start from the LHS and uterate over the array
    Iteration == Loop over the entire array
    The first index of array is 0 -> but it has nothing on it's LHS
        Thats why we start our comaprisons with the first index


8, 9, 2
8, 2, 9
2, 8, 9

if array length is 10
I am currently on index 9
what is the max number of comparisons I might need to do?

The element on index 9 can, in the worst case, go to index 0

[5, 6, 7, 8, 1]

we store a copy of one in an element called key
key = 1
[1, 5, 6, 7, 8]


len = 5
what is the index of 1 = 4
what index will 1 eventually go to / shd be = 0

if arr[4]<arr[3]
if arr[4]<arr[2]
if arr[4]<arr[1]
if arr[4]<arr[0]


'''
# IN THIS CASE, WE ARE SORTING IN ASC ORDER

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        preKey = i-1
        while preKey >= 0 and arr[preKey] > key:
            arr[preKey+1] = arr[preKey]
            preKey -= 1
        arr[preKey+1] = key
        
    
            
sample_list = [12, 11, 13, 5, 6]


insertion_sort(sample_list)
print("Sorted array is:", sample_list) 