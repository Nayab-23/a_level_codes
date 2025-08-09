'''
A percentage calculator
    -Two Inputs:
        Obtained and Total
    -Return the percentage
    -Just print the returned %
'''

def percentCalc(obtained, total):
    percentage = obtained/total
    percentage = percentage * 100
    return percentage

# finalPercent = percentCalc(8, 10)
# print(finalPercent)


# Largest num in array - any size integer array
'''
-define a fun with a good name
    func will take array as an input
    needs to return element from the array
    
    
-Largest
    It i san unsorted array, so any element can be the largest element
        -Probably need to iterate over the array
    I need to compare all the elements with each other
    I start by assuming a largest number (which is acc vvv small)
'''


def findLargest(inpArray):
    largest = inpArray[0]
    for i in inpArray:
        if i > largest:
            largest = i
    return largest

findFrom = [5, 8, 1]
foundLargest = findLargest(findFrom)
print(foundLargest)