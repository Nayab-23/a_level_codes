sentence1 = "A some of you dont even know what odd numbers are"
# sentence2 = "how are you"

# for i in sentence2:
#     print(i)
# "A for loop in python can natively iterate over characters in a string"
# # Remember in this case, we do not write the word range

'''
I want to find the number of character a in sentence1
'''
# count = 0
# for char in sentence1:
#     if char == "a":
#         count += 1
# # DO NOT FORGET TO PRINT THE COUNY AT THEN END
# print(count)

# In python, '', "", '''''' are all the same (hehe)

'''
The above code will ONLY count LOWERCASE a
What if I wanted to count all the As(as i upper and lowercase)
'''
# count = 0
# for char in sentence1:
#     if char == "a" or char == "A":
#         count += 1
# # DO NOT FORGET TO PRINT THE COUNY AT THEN END
# print(count)
# Above is a completely valid way of going abt this


# Another way, however, is to force the sentence(or each character) into a single case
count = 0
sentence1 = sentence1.lower()
for char in sentence1:
    if char.lower() == "a":
        count += 1
# DO NOT FORGET TO PRINT THE COUNY AT THEN END
print(count)