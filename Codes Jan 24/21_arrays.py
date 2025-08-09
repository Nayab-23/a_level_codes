students = ["Affaan", "Amir", "Burhan", "Miner"]

age = [5, 9, 29, 2]

"How to print all elements of the array"

print(age)
# This is not really printing ALL THE ELEMENTS inside the array
# This actually prints the entire array

"we start by figuring out the fcat that we will have to loop over the array"
"For that we start by finding out the length of the array"

for i in range(len(students)):
    print(students[i])
# This is a dumb way to print arrays

"Remember how I taught you printing strings"
# sentence2 = "how are you"
# for i in sentence2:
#     print(i)

for i in students:
    print(i)
    
    