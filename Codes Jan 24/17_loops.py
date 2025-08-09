# # for i in range(5):
# #     print("i")    
# # # print i, i, i, i, i


# "What if I want to print from 11 - 25"
# for age in range (11, 26):
#     print("working", age)

# Remeber that the first number is inclusive, the second is exclusive

"Reverse for loops"
# 9 -> 1
# normal for loop works with the assumption that we start from 0
'''
3 values
strating pt
ending pt
indicate that its rev
'''

# for i in range(9, 2, -1):
#     print(i)


'Defining Step size in for loops'
# I want to print all the odd number in a certain range
# They have a pattern of skipping one number
#         1, +2

# for i in range(1, 10, 2):
#     print(i)
    
    
"IS the following method even possible or not"      
for i in range(21):
    print(i+1) 
# This will print from 1 to 21
    

    
'''
the first arg in for loop is start arg
the second arg is end arg (exclusive)
the thrid arg is the step size / direction(if neg -> reversed)
if only one arg, it is considered as the end arg
if only two args, they are considewred as start and end ars
'''