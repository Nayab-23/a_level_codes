"How to read data off of a file?"

# KEEP THE FILE IN THE SAME FOLDER
'''
If for some rzn, not in same folder:
    file = open("<path_to_file>", "r")
    
    
    path = "C:\Users\khwaj\OneDrive\Desktop\Codes Jan 24\1\29_Files\files1.txt"
    file = open("path", "r")
        we can do thi sdirectly as well

'''

# Open the file - r signifies opening in read mode
file = open("files1.txt", "r")

# Read the entire thing -> stores all the data in a variable called text 
text = file.read()
print(text)
file.close()