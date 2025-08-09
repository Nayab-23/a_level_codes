"Make an array of size 2*3 and get the user to populate it and print out the array"

Grunt = [[0, 0, 0], [0, 0, 0]]

# List comprehension

"1-D Array of size 5"

oneD_Grunt = [0,0,0,0,0]

oneD_Smart = [0]*5
# print(oneD_Smart)

smart = [[0]*3 for _ in range(2)]
# print(smart)
'''
we use underscore whenever the index is not needed
'''

# Taking user input in the array
'''
we alr know that an index of the array is accessed using [row][column]

    inorder to populate, we would perhaps first go to the desired row, 
    and then find the column

If we had to populate one index only
    smart[0][1] = 55
Grunt = [[0, 55, 0], [0, 0, 0]]


Since there are a lot of indexes to populate, I can just iterate over them one by one
    LOOPS
        We know the total count, sizes pata hain
        We use FOR LOOPS

'''

'Iterate using for loops'
'We will first find the rows and then the columns'

for i in range(2):
    smart[i]
# This code will first access the 0th row and then the 1st row


for row in range(2):
    for col in range(3):
        smart[row][col]
        
'''
The first iteration of the outer loop takes us to row 0
now within row 0, there starts the next loop will
    Inner loop will go from 0 - 2
    
    smart[0][0]
    smart[0][1]
    smart[0][2]
Since inner loop has finished iterating, we go back to the outer loop
row = 1
Now the inner loop RESTARTS

    smart[1][0]
    smart[1][1]
    smart[1][2]
    
    
'''
"smart[1][1] - this is reprsenting an elemnt of the 2d array"

# Now lets bring everything togather and actual populate the 2d array
for row in range(2):
    for col in range(3):
        smart[row][col] = input(f"Please input the value for {row}, {col}: ")
        
        
# Now lets print the 2d array element by element

for row in range(2):
    for col in range(3):
        print(smart[row][col] )
        