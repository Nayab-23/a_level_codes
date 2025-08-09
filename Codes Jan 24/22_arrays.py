students = ["Affaan", "Rayan", "Amir", "Burhan", "Miner"]

# Search - Linear Search
'''
Trying to find a photo in an album
    open the album and start searching end-to-end
    keep in mind that albums are not sorted (usually at least)
'''

'''
comparison - check if rayan is an element of the list
since its list toh we have to iterate over all of it?
    loop over the list
    
What loop is more appropriate?
for vs while
    while because it stops when found
    for bcz we know the number of iterations
'''

# Using for loop

# for i in students:
#     if i == "Rayan":
#         print("foundddd")
#         break



# Using a while loop

lenOfList = len(students)
i = 0

# while i < lenOfList:
#     if students[i] == "Rayan":
#         print("found")
#         break
#     i+=1
        
'we are essentially mimicing a for loop'
# BUT WE CAN DO BETTER!
"USE BREAK STATEMENTS (done upar)"


"FLAG LOOPING - using bool"

# found = False

# while found == False:
#     if students[i] == "hifohdsof":
#         print("found")
#         found = True
#     i+=1
    
'What if Rayan is not in the list? - code throws an error bcz:'
'   The code tries to access non existant elements'

# I want for the code to stop as soon as the list is finished
"I want the code to stop on either finding Rayan, or when the list finishes -whichever comes first"


'''
I want the loop to keep running while I haven't found Rayan and there are
still elements in the list
'''
found = False

while found == False and i < lenOfList:
    if students[i] == "hifohdsof":
        print("found")
        found = True
    i+=1