# **MIT 6.100L, Lecture 13: Exceptions and Assertions**



High importance for programming

Descriptive Q&A notes



This lecture teaches you how to handle errors and prevent invalid operations from crashing your programs unexpectedly.

The two central concepts are:

1. **Exceptions:** How Python reports and handles errors.
2. **Assertions:** How programmers check whether assumptions about their programs are true.

These are practical programming skills. You'll use them when building projects, writing DSA solutions and debugging code.

[MIT OpenCourseWare](https://live.ocw.mit.edu)



## **1. Exceptions**

### **Q1. What is an exception in Python?**

An exception is an event that occurs during program execution when Python encounters an error or an unusual condition that interrupts normal execution.

Example:

```python
x = 10 / 0
```

Output:

```text
ZeroDivisionError
```

Python raises an exception because division by zero is invalid.

**What to write in your notebook:**

- An exception is an error event raised during program execution.
- It interrupts normal execution unless handled.
- Python provides built-in exception types.

DSA importance: Medium

Understand common exceptions and learn to identify them. You don't need extensive exception-specific DSA practice.

### **Q2. What are some common built-in exceptions in Python?**

| Exception           | When it occurs                              |
| ------------------- | ------------------------------------------- |
| `ZeroDivisionError` | Division by zero                            |
| `TypeError`         | Incompatible operation between types        |
| `ValueError`        | Correct type but invalid value              |
| `IndexError`        | Invalid sequence index                      |
| `KeyError`          | Dictionary key not found                    |
| `NameError`         | Undefined variable                          |
| `FileNotFoundError` | Requested file doesn't exist                |
| `AttributeError`    | Object doesn't have the requested attribute |

Example:

```python
numbers = [10, 20, 30]
print(numbers[5])
```

This raises `IndexError`.

**What to write:** Keep the exception table as a reference. Learn to recognize the errors rather than memorize every exception.

DSA importance: High

`IndexError`, `TypeError` and `KeyError` are particularly useful to recognize when debugging.

## **2. Handling Exceptions: try and except**

### **Q3. How can we handle exceptions in Python?**

Python provides `try` and `except` blocks to handle exceptions.

- `try`: Contains code that might raise an exception.
- `except`: Contains code that executes if a matching exception occurs.

Example:

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
```

Output:

```text
Cannot divide by zero
```

Instead of terminating unexpectedly, the program handles the error.

### **Q4. Can we handle different exceptions separately?**

Yes. We can use multiple `except` blocks.

```python
try:
    number = int(input("Enter a number: "))
    result = 10 / number
except ValueError:
    print("Enter a valid integer")
except ZeroDivisionError:
    print("Number cannot be zero")
```

Each exception has its own handling block.

### **Q5. What happens if an exception is not handled?**

If an exception isn't handled, Python propagates it up the call stack. If nothing handles it, the program terminates and displays a traceback.

Example:

```python
def calculate():
    return 10 / 0

calculate()
```

The exception occurs inside `calculate()` and propagates to the caller.

**What to write in your notebook:**

- `try` contains potentially error-producing code.
- `except` handles matching exceptions.
- Multiple `except` blocks can handle different exception types.
- Unhandled exceptions propagate through the call stack.

DSA importance: High

Understand how exceptions behave inside functions and nested function calls. This makes debugging much easier.

## **3. Other blocks associated with try**

### **Q6. What is the purpose of `else` and `finally` in exception handling?**

Python provides two additional blocks:

`else`**:** Executes when the `try` block finishes without raising an exception.

`finally`**:** Executes whether an exception occurs or not. Commonly used for cleanup operations.

Example:

```python
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Division error")
else:
    print("Result:", result)
finally:
    print("Execution completed")
```

Output:

```text
Result: 5.0
Execution completed
```

**What to write in your notebook:**

| Block     | Purpose                                        |
| --------- | ---------------------------------------------- |
| `try`     | Executes potentially problematic code          |
| `except`  | Handles matching exceptions                    |
| `else`    | Executes if no exception occurs                |
| `finally` | Executes during cleanup, regardless of outcome |

DSA importance: Low to medium

Understand their purpose and syntax. No extensive practice needed.

## **4. Raising Exceptions**

### **Q7. What does the `raise` statement do?**

The `raise` statement allows a programmer to explicitly generate an exception when an invalid condition occurs.

Example:

```python
def divide(a, b):
    if b == 0:
        raise ValueError("Denominator cannot be zero")
    return a / b
```

Here, the programmer decides when the input is invalid and raises an exception.

### **Q8. Why should we raise exceptions instead of silently ignoring errors?**

Silently ignoring errors can allow incorrect results to propagate through a program.

Consider a function that calculates the sum of digits in a string.

```python
def sum_digits(s):
    total = 0
    for char in s:
        try:
            total += int(char)
        except ValueError:
            raise ValueError("String contains a non-digit")
    return total
```

If the input contains an invalid character, the function signals the problem rather than silently returning an incorrect result.

**What to write in your notebook:**

- `raise` explicitly generates an exception.
- Use it when a function receives invalid input or encounters a condition it cannot handle appropriately.
- Prevents invalid results from silently propagating.

DSA importance: High

Useful when writing functions with input constraints and validating assumptions.

## **5. Assertions**

### **Q9. What is an assertion in Python?**

An assertion is a statement used to check whether a condition that should be true is actually true.

If the condition is false, Python raises an `AssertionError`.

Syntax:

```python
assert condition, "Error message"
```

Example:

```python
def calculate_average(grades):
    assert len(grades) != 0, "Grades cannot be empty"
    return sum(grades) / len(grades)
```

If `grades` is empty, the assertion fails and execution stops with an `AssertionError`.

### **Q10. Why are assertions useful?**

Assertions help programmers detect violations of expected conditions early.

They can check:

- Function input assumptions.
- Data structure invariants.
- Expected output conditions.
- Conditions that should always remain true during execution.

Example:

```python
def get_first_element(L):
    assert len(L) > 0, "List cannot be empty"
    return L[0]
```

### **Q11. What is defensive programming?**

Defensive programming involves writing code that checks assumptions and detects unexpected conditions instead of blindly assuming everything is correct.

Assertions are one tool for defensive programming.

**What to write in your notebook:**

- Assertions check conditions expected to be true.
- Syntax: `assert condition, message`.
- A failed assertion raises `AssertionError`.
- Used to detect violated assumptions and invariants.
- Helps locate bugs early.

DSA importance: High

Useful for checking preconditions, array boundaries and algorithm invariants during development.

**Important:** Python can disable assertions when run with optimization (`-O`). Don't use assertions for validating untrusted user input or enforcing essential production behaviour. Use explicit checks and exceptions instead.

## **6. Exceptions vs Assertions**

### **Q12. What is the difference between exceptions and assertions?**

This is one of the most important questions from the lecture.

| Exceptions                                           | Assertions                                                |
| ---------------------------------------------------- | --------------------------------------------------------- |
| Handle unexpected or invalid conditions              | Check assumptions that should always hold                 |
| Can be handled using `try/except`                    | Failed assertion raises `AssertionError`                  |
| Can be raised intentionally using `raise`            | Written using `assert`                                    |
| Suitable for input validation and recoverable errors | Suitable for checking internal assumptions and invariants |

**Example of an exception:**

```python
if age < 0:
    raise ValueError("Invalid age")
```

**Example of an assertion:**

```python
assert len(numbers) > 0
```

The distinction:

- Exceptions communicate conditions that code may need to handle.
- Assertions check whether the programmer's assumptions remain valid.

DSA importance: Very high

Understand this distinction well. It helps you design reliable functions and debug algorithms.

## **7. MIT's Pairwise Division Problem**

### **Q13. How can exceptions and assertions be combined to validate a function?**

MIT introduces a function called `pairwise_div()`.

Its requirements are:

- Two non-empty lists.
- Both lists must have equal lengths.
- Both lists contain numbers.
- Raise `ValueError` if the denominator list contains zero.

Example:

```python
L1 = [4, 5, 6]
L2 = [1, 2, 3]
```

Expected result:

```text
[4.0, 2.5, 2.0]
```

A suitable implementation:

```python
def pairwise_div(Lnum, Ldenom):
    assert len(Lnum) == len(Ldenom)
    assert len(Lnum) > 0
    result = []
    for i in range(len(Lnum)):
        if Ldenom[i] == 0:
            raise ValueError("Zero denominator")
        result.append(Lnum[i] / Ldenom[i])
    return result
```

Notice the difference:

- Assertions check the function's preconditions.
- `raise ValueError` reports an invalid denominator.

**What to write in your notebook:** Pairwise division demonstrates how assertions validate assumptions and exceptions report invalid input conditions.

DSA importance: High

You don't need to memorize this particular implementation. Understand the design.

## **8. Final Revision Sheet**

## **Lecture 13: Important Descriptive Questions**

**Exceptions**

1. What is an exception?
2. What are common built-in exceptions?
3. How do `try` and `except` work?
4. How can multiple exceptions be handled?
5. What are `else` and `finally`?
6. What is the purpose of `raise`?

**Assertions**

7. What is an assertion?
8. Why are assertions used in defensive programming?
9. What is the difference between assertions and exceptions?
10. How can assertions check function preconditions?

**Application**

11. How do exceptions and assertions work together?
12. How can invalid inputs be prevented from producing incorrect results?

## **9. DSA importance and study priority**

| Topic                       | Importance | Recommended effort   |
| --------------------------- | ---------- | -------------------- |
| Common exceptions           | High       | Understand           |
| `try` and `except`          | High       | Practise basic usage |
| Multiple exception handling | Medium     | Understand           |
| `else` and `finally`        | Low        | Know syntax          |
| `raise`                     | High       | Practise once        |
| Assertions                  | High       | Practise             |
| Exceptions vs assertions    | Very high  | Master               |
| Pairwise division example   | Medium     | Understand logic     |

## **10. Practice exercises**

Try these three exercises:

1. Write a function that accepts a number and raises `ValueError` if it is negative.
2. Write a function that calculates the average of a list, handling an empty list appropriately.
3. Implement `pairwise_div()` independently using the requirements above.

Don't spend hours solving exception-specific problems. These concepts are mainly about writing robust programs.

## **11. Official resources**

- [MIT Lecture 13 slides (PDF)](https://live.ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/mit6_100l_f22_lec13.pdf?utm_source=chatgpt.com)
- [MIT 6.100L course materials](https://sicp-s1.mit.edu/6.100L_fa22?utm_source=chatgpt.com)
- [Lecture 13 finger exercise solutions](https://ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/mit6_100l_f22_ex13_sol.pdf?utm_source=chatgpt.com)

## **My recommendation 🎯**

The three concepts I want you to retain from this lecture are:

1. `try/except`**:** Handle errors appropriately.
2. `raise`**:** Explicitly report invalid conditions.
3. `assert`**:** Check assumptions that should always be true.

Don't over-practise this lecture. Understand the concepts, implement two or three small examples, and move forward.

Lecture 14 introduces **Dictionaries**, which are particularly important for DSA because they provide the foundation for hash-map-based problem solving.

That's a lecture worth investing more practice time in. 🚀