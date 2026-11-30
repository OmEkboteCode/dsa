######################################
# EXAMPLE: Exceptions with summing digits in a string
######################################

# Not using exceptions
def sum_digits(s):
    """ s is a non-empty string containing digits
    Returns sum of all characters that are digits """
    total = 0
    for char in s:
        if char in '0123456789':
            val = int(char)
            total += val
    return total

# print(sum_digits("123"))
# print(sum_digits("123abc"))


# Using exceptions around potentially problematic code
# Print that an error happened and let the program keep going
def sum_digits_except(s):
    """ s is a non-empty string containing digits
    Returns sum of all characters that are digits """
    total = 0
    for char in s:
        try:
            val = int(char)
            total += val
        except:
            print("couldn't convert character", char)
    return total

# print(sum_digits_except("123"))
# print(sum_digits_except("123abc"))


# Raising our own more informative error
# This is typically what you'd be asked to do in this class
def sum_digits_raise(s):
    """ s is a non-empty string containing digits
    Returns sum of all characters that are digits """
    total = 0
    for char in s:
        try:   
            val = int(char)
            total += val
        except:
            raise ValueError("string contained a character") 
    return total
            
# print(sum_digits_raise("123"))
# print(sum_digits_raise("123abc"))


# Note the assert statement activates when s is passed as ""
# def sum_digits_assert(s):
#     """ s is a non-empty string containing digits
#     Returns sum of all characters that are digits """
#     assert len(s) != 0, "s is empty"
#     total = 0
#     for char in s:
#         try:
#             val = int(char)
#             total += val
#         except:
#             raise ValueError("string contained a character") 
#     return total

def sum_digits_assert(s):
    # assert len(s) != 0, "s is empty"
    assert len(s) != 0, "s is empty"
    total = 0
    for char in s:
        try:
            val = int(char)
            total += val
        except:
            raise ValueError("String contained a character")
    return total

# print(sum_digits_assert(""))
# print(sum_digits_assert("123"))
# print(sum_digits_assert("123abc"))

######################################
# EXAMPLE: Exceptions with user input
######################################

def divide_nums1():
    a = int(input("Tell me one number: "))
    b = int(input("Tell me another number: "))
    print(a/b)

# divide_nums1()


def divide_nums2():
    try:
        a = int(input("Tell me one number: "))
        b = int(input("Tell me another number: "))
        print(a/b)
    except:
        print("Bug in user input")

# divide_nums2()

def divide_nums():
    try:
        a = int(input("Number1: "))
        b = int(input("Number2: "))
    except:
        print("Bug in user input")


def divide_nums3():
    try:
        a = int(input("Tell me one number: "))
        b = int(input("Tell me another number: "))
        print("a/b = ", a/b)
        print("a+b = ", a+b)
    except ValueError:
        print("Could not convert to a number.")
    except ZeroDivisionError:
        print("Can't divide by zero")
        print("a/b = infinity")
        print("a+b =", a+b)
    except:
        print("Something went very wrong.")

# divide_nums3()



#########################################
########### YOU TRY IT ##################
##########################################
def pairwise_div(Lnum, Ldenom):
    """ Lnum and Ldenom are non-empty lists of 
        equal lengths containing numbers

    Returns a new list whose elements are the pairwise 
    division of an element in Lnum by an element in Ldenom. 

    Raise a ValueError if Ldenom contains 0. """
    assert Lnum == Ldenom, "lists not equal length"
    assert len(Lnum) or len(Ldenom) == 0, "List is empty"
    # your code here 
    # challenge: write this with list comprehension!
    L = []
    # if 0 in Ldenom:
        
    #i is 0,1,2,3....
    # return [Lnum[i]/Ldenom[i] for i in range(len(Lnum))]
    for i in range(len(Lnum)):
        try:
            L.append(Lnum[i]/Ldenom[i])
        except:
            raise ValueError("Can't divide by zero") 
    return L
    
# For example:
L1 = [4,5,6]
L2 = [1,2,3]    
# print(pairwise_div(L1, L2))  # prints [4.0,2.5,2.0]

L1 = [4,5,6]
L2 = [1,0,3]    
# print(pairwise_div(L1, L2))  # raises a ValueError

## to run after introducing assertions
L1 = [4,5,6,7,8]
L2 = [1,8,3]    
# print(pairwise_div(L1, L2))  # raises an AssertionError

L1 = []
L2 = []    
# print(pairwise_div(L1, L2))  # raises an AssertionError


#########################################


#######################################
## EXAMPLE: Longer exceptions and lists example
#######################################
def get_stats(class_list, avg_func):
    """ class_list is a list of student info: 
            * name as a list
            * grades as a list
        avg_func is a function that takes in a list and returns a float
    """
    new_stats = []
    for person in class_list:
        new_stats.append([person[0], person[1], avg_func(person[1])])
    return new_stats 

test_grades = [[['peter', 'parker'], [10.0, 55.0, 85.0]], 
               [['bruce', 'wayne'], [10.0, 80.0, 75.0]],
               [['captain', 'america'], [80.0,10.0,96.0]],
               [['thor'], []]]

## Note in the get_stats function calls below, 
## we are passing the various avg1/2/3 function names as params
## to test different avg function behaviours with the same data

# avg function: version without an exception
def avg1(grades):
    return (sum(grades))/len(grades)
# print(get_stats(test_grades, avg1))
    

# avg function: version with an exception
def avg2(grades):
    try:
        return sum(grades)/len(grades)
    except ZeroDivisionError:
        print('warning: no grades data')
# print(get_stats(test_grades, avg2))


# avg function: version with an exception
def avg3(grades):
    try:
        return sum(grades)/len(grades)
    except ZeroDivisionError:
        print('warning: no grades data')
        return 0.0
# print(get_stats(test_grades, avg3))


# avg function: version with assert
def avg4(grades):
    assert len(grades) != 0, 'warning: no grades data'
    return sum(grades)/len(grades)
# print(get_stats(test_grades, avg4))


#########################################
########### ANSWERS TO YOU TRY IT ##################
##########################################
def pairwise_div(Lnum, Ldenom):
    """ Lnum and Ldenom are non-empty lists of 
        equal lengths containing numbers

    Returns a new list whose elements are the pairwise 
    division of an element in Lnum by an element in Ldenom. 

    Raise a ValueError if Ldenom contains 0. """
    assert (len(Lnum) == len(Ldenom)), 'lists not equal length'
    assert Lnum != [], 'list is empty'
    if 0 in L2:
        raise ValueError
    else:
        L = []
        for i in range(len(Lnum)):
            L.append(Lnum[i]/Ldenom[i])
        return L
    ## with list comprehensions
    ## return [Lnum[i]/Ldenom[i] for i in range(len(Lnum))]

    
# For example:
L1 = [4,5,6]
L2 = [1,2,3]    
# print(pairwise_div(L1, L2))  # prints [4.0,2.5,2.0]

L1 = [4,5,6]
L2 = [1,0,3]    
# print(pairwise_div(L1, L2))  # raises a ValueError

##############################################
################### AT HOME ###################
################################################
def pairwise_div(Lnum, Ldenom):
    """ Lnum and Ldenom are non-empty lists of equal lengths
        containing numbers
    Returns a new list whose elements are the pairwise 
    division of an element in Lnum by an element in Ldenom. 
    Raise a ValueError if L2 contains 0 or if the code can't 
    perform the division for some reason. """
    # your code here


##############################################
################### ANSWERS TO AT HOME ###################
################################################
def pairwise_div(Lnum, Ldenom):
    """ Lnum and Ldenom are non-empty lists of equal lengths
        containing numbers
    Returns a new list whose elements are the pairwise 
    division of an element in Lnum by an element in Ldenom. 
    Raise a ValueError if L2 contains 0 or if the code can't 
    perform the division for some reason. """
    assert (len(Lnum) == len(Ldenom)) and (len(Ldenom) != 0)
    L = []
    for i in range(len(Lnum)):
        try:
            L.append(Lnum[i]/Ldenom[i])
        except:
            raise ValueError
    return L


def sum_str_lengths(L):
    """L is a non empty list containing str or non empty sublists of str
    returns the sum of the lengths of all strings In L and all strings in the sublists of L"""

    total = 0

    for i in L:
        if type(i) == list:
            for sub in i:
                if type(sub) != str:
                    raise ValueError("Sublist contains a non-string element")
                total += len(sub)
        elif type(i) == str:
            total += len(i)
        else:
            raise ValueError("list contains a non-string element")
    return total

# print(sum_str_lengths(["abcd", ["e", "fg"]]))  # 7

def pairwise_div(Lnum, Ldenom):
    assert len(Lnum) > 0 and len(Ldenom)>0, "Lists must be non-empty"
    assert len(Lnum) == len(Ldenom), "Lists must have equal length"
    L = []
    
    for i in range(len(Lnum)):
        if Ldenom[i] == 0:
                raise ValueError("Can't divide with 0")
        L.append(Lnum[i]/Ldenom[i])
    return [Lnum[i]/Ldenom[i] for i in range(len(Lnum))]

# print(pairwise_div([4, 5, 6], [1, 2, 3]))  # [4.0, 2.5, 2.0]


def safe_get(L, idx, default=None):
    try:
        return L[idx]
    except IndexError:
        return default

# print(safe_get([10, 20, 30], 1))  # 20
# print(safe_get([10, 20, 30], 10))  # -1


def factorial_checked(n):
    factorial = 1
    if type(n) != int or n<0:
        raise ValueError("n must be a non-negative integer")
    result = 1
    for i in range(2, n+1):
        result *= i
    return result

# print(factorial_checked(-2))

def parse_and_divide(tokens, divisor_str):
    """tokens is list of strings and divisor_str is a string
    returns a list of string converted into integer quotients for evey valid integer string in tokens
    """
    divisor = int(divisor_str)
    if divisor == 0:
        raise ZeroDivisionError("Divisor can't be zero")
    quotients = []
    for items in tokens:
        try:
            num = int(items)
            quotients.append(num//divisor)
        except ValueError:
            continue
    return quotients

# print(parse_and_divide(["10", "abc", "25", "7"], "5"))  # [2, 5, 1]

def is_non_decreasing(L):
    for i in range(len(L)-1):
        if L[i] > L[i+1]:
            return False
    return True

def merge_sorted_checked(A, B):
    assert is_non_decreasing(A), "Input A must be sorted"
    assert is_non_decreasing(B), "Input B must be sorted"

    merged = []
    i, j = 0, 0
    while i < len(A) and j < len(B):
        if A[i] <= B[j]:
            merged.append(A[i])
            i += 1
        else:
            merged.append(B[j])
            j+=1
    merged.extend(A[i:])
    merged.extend(B[j:])

    assert len(merged) == len(A) + len(B), "Merged length invariant violated"
    assert is_non_decreasing(merged), "Merged output is not sorted"
    return merged

# print(merge_sorted_checked([1, 4, 7], [2, 4, 9]))  # [1, 2, 4, 4, 7, 9]

def compute_roster_averages(roster, empty_policy="zero"):
    assert empty_policy in ("raise", "zero"), " Unsupported empty_policy"
    L = []
    for student, grades in roster:
        try:
            avg_score = sum(grades)/len(grades)
        except ZeroDivisionError:
            if empty_policy == "zero":
                avg_score = 0.0
            else:
                raise ValueError(f"No grades recorded for {student}")
        L.append([student[:], grades[:], avg_score])
    return L
data = [[["Peter", "Parker"], [80.0, 90.0]], [["Deadpool"], []]]
# print(compute_roster_averages(data, "zero"))


def apply_op(op, a, b):
    if op == "div":
        return a/b
    elif op == "mod":
        return a % b
    elif op == "pow":
        return a**b
    else:
        raise ValueError(f"Unknown operation: {op}")
