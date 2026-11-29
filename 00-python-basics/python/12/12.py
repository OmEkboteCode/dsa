## List comprehensions

L = [e**2 for e in range(6)] 	
# print(L)
L = [e**2 for e in range(8) if e%2 == 0] 
# print(L)
L = [[e,e**2] for e in range(4) if e%2 != 0] 
# print(L)

# Equivalent function to a list comprehension
# Notice how verbose this is!!
def f(expr, old_list, test = lambda x: True):
    new_list = []
    for e in old_list:
        if test(e):
            new_list.append(expr(e))
    return new_list

########## YOU TRY IT #############
## What is returned by this list comprehension expression?
# L = [x**2 for x in [2, 'a', 3, 4.0] if type(x) == int] 
# print(L)

###################################



## Keyword arguments aka default parameters
#########################
### EXAMPLE: bisection square root as a function (from lec 7)
#########################
def bisection_root(x):
    epsilon = 0.01
    low = 0
    high = x
    guess = (high + low)/2.0
    while abs(guess**2 - x) >= epsilon:
        if guess**2 < x: 
            low = guess
        else: 
            high = guess
        guess = (high + low)/2.0
    return guess


# print(bisection_root(4))
# print(bisection_root(123))

#########################
### EXAMPLE: improved bisection square root as a function
# takes in x and an epsilon
#########################
def bisection_root_new(x, epsilon):
    num_guesses = 0
    low = 0
    high = x
    guess = (high + low)/2.0
    while abs(guess**2 - x) >= epsilon:
        if guess**2 < x: 
            low = guess
        else: 
            high = guess
        guess = (high + low)/2.0
        num_guesses += 1
    print('num_guesses =', num_guesses)
    return guess

# print(bisection_root_new(123, 0.1))
# print(bisection_root_new(123, 0.00001))


#########################
### EXAMPLE: improved bisection square root as a function
# takes in x and an epsilon as a default parameter
#########################
def bisection_root_new(x, epsilon=0.01):
    num_guesses = 0
    low = 0
    high = x
    guess = (high + low)/2.0
    while abs(guess**2 - x) >= epsilon:
        if guess**2 < x: 
            low = guess
        else: 
            high = guess
        guess = (high + low)/2.0
        num_guesses += 1
    print('num_guesses =', num_guesses)
    return guess

# print(bisection_root_new(123))
# print(bisection_root_new(123, 0.5))
# print(bisection_root_new(123, epsilon=0.00001))
# print(bisection_root_new(epsilon=0.001, x=123)) 


#################
## EXAMPLE: function returning a function
#################
def make_prod(a):
    def g(b):
        return a*b
    return g

# # call it this way 1
# val = make_prod(2)(3)
# print(val)

# # call it this way 2
# doubler = make_prod(2)
# val = doubler(3)
# print(val)


#######################################
##### STEPS TO DEBUG THE FOLLOWING BUGGY CODE ########
#######################################
## STEP 1: run it with test cases
def is_pal(x):
    """ Returns True is list x is a palindrome and False otherwise """
    temp = x[:]
    temp.reverse()
    if temp == x:
        return True
    else:
        return False

# print(is_pal(list('abcba')))  # input is ['a','b','c','b','a']
# print(is_pal(list('ab')))     # input is ['a','b']

## STEP 2: add print statements about halfway through       
def is_pal(x):
    """ Returns True is list x is a palindrome and False otherwise """
    temp = x
    temp.reverse
    print(temp, x)  # add this
    if temp == x:
        return True
    else:
        return False

# print(is_pal(list('abcba')))  # input is ['a','b','c','b','a']
# print(is_pal(list('ab')))     # input is ['a','b']
 
## STEP 3: Add more print statements before and after critical points
def is_pal(x):
    """ Returns True is list x is a palindrome and False otherwise """
    temp = x
    print('before reverse', temp, x)  # add this
    temp.reverse
    print('after reverse', temp, x)  # add this
    if temp == x:
        return True
    else:
        return False
 
# print(is_pal(list('abcba')))  # input is ['a','b','c','b','a']
# print(is_pal(list('ab')))     # input is ['a','b']

## STEP 4: Fix one issue, notice something is still wrong
def is_pal(x):
    """ Returns True is list x is a palindrome and False otherwise """
    temp = x
    print('before reverse', temp, x)
    temp.reverse()                      # fix this
    print('after reverse', temp, x)
    if temp == x:
        return True
    else:
        return False

# print(is_pal(list('abcba')))  # input is ['a','b','c','b','a']
# print(is_pal(list('ab')))     # input is ['a','b']

## STEP 5: Recall with lists, aliasing/mutability is an issue
def is_pal(x):
    """ Returns True is list x is a palindrome and False otherwise """
    temp = x[:]     # fix this
    print('before reverse', temp, x)
    temp.reverse()
    print('after reverse', temp, x)
    if temp == x:
        return True
    else:
        return False

# print(is_pal(list('abcba')))  # input is ['a','b','c','b','a']
# print(is_pal(list('ab')))     # input is ['a','b']


########## YOU TRY IT AT HOME #############
## Write a list comprehension expression that uses a list named L.
# It makes a new list whose elements are the middle 
# character of strings whose length is 3. 

# If L = ['abc', 'm', 'p', 'xyz', '123', 57]
# It makes ['b', 'y', '2']
L = ['abc', 'm', 'p', 'xyz', '123', 57]

# print([e[1] for e in L if len(e) == 3 and type(e) == str])

## There is a file lec12_wordle.py that is buggy!
## Try to fix the code to play the game correctly
###################################


########## ANSWERS TO YOU TRY IT AT HOME #############
## Write a list comprehension expression that uses a list named L.
# It makes a new list whose elements are the middle 
# character of strings whose length is 3. 

# If L = ['abc', 'm', 'p', 'xyz', '123']
# It makes ['b', 'y', '2']
L = ['abc', 'm', 'p', 'xyz', '123', 57]
# print([e[1] for e in L if len(e)==3 and type(e)==str])
###################################

import math

def count_sqrts(nums_list):
    """nums_list is a list containing positive int with no duplicate and returns
    number of elements in nums_list are exact squares of elements in the same list(including itself)"""
    # count = 0
    # for e in nums_list:
    #     if e**0.5 in nums_list:
    #         count +=1
    squares_present = [x for x in nums_list if x**0.5 in nums_list]
    return len(squares_present)


# print(count_sqrts([3, 4, 2, 1, 9, 25]))


# def clip_value(val, low=0, high=100):
#     """val, low, high are int with high>= low
#     Returns val clamped to the inclusive interval [low, high]"""

#     assert low <= high
#     if val <low:
#         return low
#     if val > high:
#         return high
#     return val

# print(clip_value(-10) == 0)
# assert clip_value(0) == 0
# assert clip_value(42) == 42
# assert clip_value(100) == 100
# assert clip_value(150) == 100

nums = [-4, -1, 0, 2, 3, 5, 8]

def even_cubes_above_threshold(nums, min_val=0):
    """
    nums is int list 
    returns a new list containing x**3 for every element x in nums that is even and satisfies x>min_val"""
    newList = [x**3 for x in nums if x%2 == 0 and x>min_val]

    return newList
# data = [-4, -1, 0, 2, 3, 5, 8]
# print(even_cubes_above_threshold(data))  # [8, 512]
# print(even_cubes_above_threshold(data, min_val=-5))


def row_sums(grid):
    """
    grid (non empty list)
    Returns a new list containing the sum of each row in grid"""
    assert len(grid)>0
    return [sum(row) for row in grid]

# matrix = [[1, 2, 3], [4, 5, 6], [-1, 0, 1]]
# print(row_sums(matrix))  # [6, 15, 0]


def count_in_window(vals, lo, hi):
  assert lo <= hi
  count = 0
  for i in range(0, len(vals)-1):
    if lo <= vals[i] <= hi:
      print(vals[i])
      count += 1
  return count

# print(count_in_window([5, 10, 15, 20], 5, 15))  # 3
# print(count_in_window([], 0, 10))

def binary_search_first(sorted_nums, target):
    left = 0
    right = len(sorted_nums)-1
    ans = -1
    while left <= right:
        mid = (left+right) //2
        if sorted_nums[mid]==target:
            ans = mid
            right = mid -1
        elif sorted_nums[mid]<target:
            left = mid + 1
        else:
            right = mid - 1
    return ans

# def run_tests(search_fn):
#   assert search_fn([], 5) == -1
#   assert search_fn([5], 5) == 0
#   assert search_fn([5], 9) == -1
#   assert search_fn([2, 4, 6, 8], 2) == 0
#   assert search_fn([2, 4, 6, 8], 8) == 3
#   assert search_fn([1, 3, 3, 3, 7, 9], 3) == 1
#   assert search_fn([10, 20, 30], 5) == -1
#   assert search_fn([10, 20, 30], 50) == -1


# run_tests(binary_search_first)
# print("All boundary and branch assertions passed.")

def select_transformed(words, min_len=3, upper=False):
    return [w.lower() if (upper) else w.lower() for w in words if len(w)>= min_len]