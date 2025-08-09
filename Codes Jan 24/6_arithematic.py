"Normal diivision will give you answer in decimal if necessary"
"if you try to make a decimal number into an int, it will DROP THE DECIMAL, NOT ROUND OFF"
"double / will result in integer division"

'''
598 - Fixed size integer 
How do I get each number to print individually using arithematic operators only? 
'''

x = 590
'''
We needed a way to extract the last number
We needed a way to store the remaining number
'''
third_number = x % 10
remaining_number = x // 10

print(third_number)
# print(remaining_number)

second_number = remaining_number % 10
remaining_number = remaining_number // 10

print(second_number)
print(remaining_number)


