

A2s = "They are spending time in farewells instead of studying"

# Picking the first 4 cahracters from a string
'''
Stirngs are basically an array of characters
That means everything you can do with a list/array you can do
with strings

T->0
h->1
.
.
''' 
'first 4 characters means -> from index 0-3'
slice1 = A2s[0:4]
'0 is included, 4 is not inlcuded in the output'
"The starting index is included, and it goes UPTIL (< NOT <=) the end pt"

print(slice1)

# Pick the first 5 characters
slice2 = A2s[0:5]
"Space is also included in characters"



# LOOPING OVER STRINGS
"Count the number of 'e's in the given string"


strLength = len(A2s)

print(strLength)

# Indexing strings
"Just like an array"
print(A2s[2])


"I can loop over strings like an array too"

count = 0

for i in range(strLength):
    if A2s[i] == "e":
        count += 1 #Akin to writing count = count + 1
        
print(count)

count = 0

# SMART WAY

for i in A2s:
    if i == "e":
        count +=1
        
print(count)


'''
in python, 
''
""
and triple quotes are alll interchangable
'''