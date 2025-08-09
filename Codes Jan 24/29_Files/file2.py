# "what if I want to read the file line by line"

# # I will still be opening it in read mode
# file = open("files1.txt", "r")

# L1 = file.readline()
# print(L1)
# file.close()


"HOW TO PRINT THE FIRST 2 LINES???"

# file = open("files1.txt", "r")

# for i in range(2):
#     line = file.readline()
#     line = line.strip()
#     print(line)
# file.close()
    
'''
strip()

It removes the leading/trailing white spaces from a string 
'''

file = open("files1.txt", "r")
for variable in file:
    print(variable.strip())
    
file.close()

# the above code is printing basically till End Of File