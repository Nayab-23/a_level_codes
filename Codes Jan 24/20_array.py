'''
Arrays are a collection of items of the same datatype stored inside a variable
An array is a contingous chunk of memory - no gaps in between, adjacent, one after the other
[---y----r-----a------x-------------(-----)--------------------]
'''
"A string is an array of characters"

# Python has no arrays, it has an advanced data structure named list

# How to make an array in python
# An array of strings

students = ["Affaan", "Amir", "Burhan", "Miner"]

age = [5, 9, 29, 2]


# How to find the number of elements in an array
num_of_kids = len(students)
print(f"Number of children in class is {num_of_kids}")

# Accessing a known position in the array
name = students[1]
'This will return the SECOND ELEMENT in the array'

'''
In arrays, indexing always starts from 0, however, 
size will be calcultaed from one
'''
