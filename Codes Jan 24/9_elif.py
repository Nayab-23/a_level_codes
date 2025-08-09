'''
You are running an amusement park, where you strictly enforce height limits:
    a person whi is taller than 150 cm can only go to the roller coaster 
    a person who is taller than 130 cm can only go to the london eye. 
    All other people go to tea cups
'''

"160 = ROLLER COASTER - 140 = London Eye - 100 = Tea Cups"

usr_height = int(input("What u height: "))

if usr_height > 150:
    print("shera jao roller coaster par")
elif usr_height > 140:
    print("tum toh tota and maina hou -> go to London Eye")
else:
    print("nonon, tea cups it is ")
    
    
'''
else has no condition, and is executed ONLY when if is not
elif has a condition, but is only executed when the condition (if / elif) above it is not
'''

'''
if
elif
elif
'''
    
