'''
In order to understand recursion, you must first understand
recursion

recursion is the act of calling a function from within a function
    OBVIOUSLY we need functions to be able to do this
'''


# def double(x):
#     y = x*2
#     print(y)
#     double(y)
    
# double(1)
'''
double(1)
    y = 1 * 2
    ->2
    double (2)
        y = 2*2
        ->4
        double(4)
            .
            .
            .
'''
# In order to wake up, we need A BASE CASE -> stopping condition
    
def double(x):
    y = x*2
    print(y, "\n")
    if y > 10000: #base case
        return y
    else: #general case
        double(y)
    
# double(1)

'I want to count backwards from a number, eg: count_down(5) -> 5,4,3,2,1,0'

def count_down(number):
    if number == 0:
        print(number)
        return
    else:
        print(number)
        number -= 1
        count_down(number)
        
# count_down(10)


# 5! = 5*4*3*2*1
# 0! = 1
# -1! = NOT POSSIBLE
# factorial always goes down till 0


def fact(num):
    if num == 0:
        return 1
    else:
        return num * fact(num-1)
    
'''
5! = 5*__
    4! = 4 * __
        3! = 3 * __
            2! = 2 * __
                1! = 1 * __
                    0! = 1
'''