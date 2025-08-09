"A 2-D Array is like a matrix"

# I use the terms list and arrays interchangeably - pls make peace with this

'''
|1 0|
|0 1|
This is what a matrix looks like

How to emulate/recreate these in python
-Rows and columns
-What is a 1-D array like
    [1, 2, 3, 4]
    A single row
    4 columns
    
[1, 2]
[11, 22]

-A python list can contain any datatype
    lists - Yes a list can also contain lists!!

[[1, 2], [11, 22]] - this is how we code

Now they look like the following - the actual representation 
WHAT U NEED TO IMAGINE IT LOOKS LIKE

[[1, 2],
[11, 22]]


[55, 22, 33]
  0   1   2


   0  1  2
0 [1, 2, 3]
1 [4, 5, 6]
2 [7, 8, 9]

How do we write the coordinates of an element
[row, column]

5 = [1, 1]
6 = [1, 2]

'''

# Coding a 2D Array
random2d = [[55, 66, 88], [95, 64, 98]]

# How to print an entire 2D Array - wrong method

# print(random2d)
"This will print in the same way you populate it"


# How to access an element from a 2D Array
'A single digit in this case - I want to store the number 98'
# pressureA = random2d[1][2]
# print(pressureA)


pressures = random2d[0]
print(pressures)
'This prints the first row'



'''
When we indexed by saying random2d[1][2]
    -random2d[1]    - Now we have the first row
    -(random2d[1])[2] - Index 2 of the first row is picked
'''