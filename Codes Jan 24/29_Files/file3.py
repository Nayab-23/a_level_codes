# file = open("file2.txt", "w")
# '''
# I did not have a file2.txt created before executing this code,
# the code created the file, opened it, wrote to it and then closed it hehe
# '''
# file.write("Mary had a little lamb")

# file.close()


"I want to create a file of names of everyone in the class, storing using iuser input"
'''
    -6 students rn
    -need to take input from all
    -iterative work
    -count known
        -FOR LOOP
'''

# file = open("file2.txt", "w")

# for i in range(6):
#     name = input("please enter your name: ")
#     file.write(name)
    
# file.close()
    
    
'''
Write will override the existing text
This code will write all names in the same line
    kindalikethisandthenitbecomeshardtoread
'''

# How do I add the names in different lines?

file = open("file2.txt", "w")

for i in range(6):
    name = input("please enter your name: ")
    file.write(name +"\n")
# \n is used to denote newline
file.close()