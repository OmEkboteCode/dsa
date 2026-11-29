# **MIT 6.100L, Lecture 12: List Comprehensions, Functions as Objects, Testing and Debugging**



Important for Python and DSA

Descriptive Q&A notes



This lecture brings together several programming concepts. The most useful topics for your current DSA preparation are **list comprehensions, function arguments, and systematic debugging**.

We'll use descriptive questions and concise answers, with notebook points and DSA importance for each topic.

## **1. List Comprehensions**

### **Q1. What is a list comprehension?**

A list comprehension is a concise way to create a new list by applying an expression to elements of an existing iterable, optionally filtering elements using a condition.

**Example:**

```python
numbers = [1, 2, 3, 4, 5]
squares = [x**2 for x in numbers]
print(squares)
```

Output:

```text
[1, 4, 9, 16, 25]
```

### **Q2. What is the general syntax of a list comprehension?**

```python
[expression for item in iterable if condition]
```

It has three parts:

1. Expression: What value should be added to the new list?
2. Iteration: Which elements should be processed?
3. Condition (optional): Which elements should be included?

### **Q3. How can list comprehensions filter elements?**

You can add an `if` condition to include only elements satisfying a particular condition.

```python
numbers = [1, 2, 3, 4, 5, 6]
even = [x for x in numbers if x % 2 == 0]
print(even)
```

Output:

```text
[2, 4, 6]
```

### **Q4. How are list comprehensions different from ordinary loops?**

Both can produce the same result, but list comprehensions express the transformation more concisely.

**Using a loop:**

```python
squares = []
for x in numbers:
    squares.append(x**2)
```

**Using comprehension:**

```python
squares = [x**2 for x in numbers]
```

### **What to write in your notebook**

- List comprehension creates a new list from an iterable.
- It can transform and filter elements.
- It provides a concise alternative to loops that build lists.

```python
[expression for item in iterable if condition]
```

**DSA importance: High.** Useful for transforming, filtering and constructing lists. However, understand ordinary loops first. List comprehensions do not replace every loop.

## **2. Functions as Objects**

### **Q5. What does it mean that functions are first-class objects in Python?**

Functions can be treated like other objects. They can be assigned to variables, passed as arguments and returned from other functions.

Example:

```python
def square(x):
    return x**2

f = square
print(f(5))
```

Output:

```text
25
```

Here, `f` refers to the same function as `square`.

### **Q6. What is a higher-order function?**

A higher-order function is a function that accepts another function as an argument, returns a function, or both.

Example:

```python
def apply_function(f, x):
    return f(x)

def square(n):
    return n**2

print(apply_function(square, 5))
```

Output:

```text
25
```

### **Q7. What is the difference between passing a function and calling a function?**

- `square` passes the function object.
- `square(5)` executes the function and produces its result.

This distinction is important when working with callbacks and higher-order functions.

### **What to write in your notebook**

- Functions are first-class objects in Python.
- They can be passed as arguments and returned as values.
- Higher-order functions accept or return other functions.
- `f` refers to a function; `f()` calls it.

**DSA importance: Medium.** Useful for custom sorting, callbacks and functional programming. Understand the concept without spending excessive time on advanced examples.

## **3. Default and Keyword Arguments**

### **Q8. What are default arguments in Python functions?**

A default argument is a parameter that automatically receives a predefined value when the caller doesn't provide one.

Example:

```python
def greet(name, message="Hello"):
    print(message, name)

greet("Om")
greet("Om", "Welcome")
```

Output:

```text
Hello Om
Welcome Om
```

In the first call, Python uses the default value `"Hello"`.

In the second call, the supplied argument overrides the default.

### **Q9. What are keyword arguments?**

Keyword arguments allow you to pass values to parameters by explicitly specifying their names.

```python
def student(name, age):
    print(name, age)

student(age=19, name="Om")
```

Output:

```text
Om 19
```

The order doesn't matter when you specify parameter names.

### **Q10. What are the rules for default and keyword arguments?**

1. Parameters with default values must come after parameters without default values in a function definition.
2. Positional arguments are matched according to their order.
3. Keyword arguments are matched using parameter names.
4. You cannot place a positional argument after a keyword argument in a function call.

Example:

```python
def calculate(x, epsilon=0.01):
    return x * epsilon

calculate(10)
calculate(10, 0.1)
calculate(x=10, epsilon=0.1)
```

All three calls are valid.

### **What to write in your notebook**

- Default arguments provide predefined parameter values.
- A supplied argument overrides its default.
- Keyword arguments identify parameters by name.
- Default parameters must follow non-default parameters in a function definition.

**DSA importance: High.** Helps write flexible, reusable functions and understand Python APIs. Default arguments are common in libraries and algorithm implementations.

## **4. Functions Returning Functions**

### **Q11. Can a function return another function in Python?**

Yes. Since functions are first-class objects, one function can return another function as its result.

Example:

```python
def make_multiplier(a):
    def multiply(b):
        return a * b
    return multiply

double = make_multiplier(2)
print(double(5))
```

Output:

```text
10
```

Here:

1. `make_multiplier(2)` creates a function.
2. That function remembers the value `2`.
3. `double(5)` executes the returned function.
4. The result is `2 * 5 = 10`.

### **Q12. What is a closure?**

A closure is a function that retains access to variables from its enclosing scope, even after the enclosing function has finished executing.

In the previous example, `multiply` retains access to `a`, whose value is 2.

This is called a closure.

### **What to write in your notebook**

- A function can return another function.
- An inner function can access variables from its enclosing function.
- A closure retains access to those enclosing variables.

**DSA importance: Low to medium.** Not essential for basic DSA, but useful for understanding advanced Python, decorators and callbacks.

## **5. Testing and Debugging**

Very high importance

This section is especially valuable. Writing code is only half the job. You also need to establish whether it works correctly.

### **Q13. What is defensive programming?**

Defensive programming means designing programs to reduce errors and handle unexpected situations.

MIT identifies three useful practices:

1. Write function specifications.
2. Divide programs into smaller modules.
3. Check input and output conditions using assertions.

Example:

```python
def divide(a, b):
    assert b != 0
    return a / b
```

The assertion checks that the denominator isn't zero.

### **Q14. What is testing or validation?**

Testing is the process of checking whether a program produces the expected output for given inputs.

Example:

```python
def square(x):
    return x * x

print(square(3) == 9)
print(square(5) == 25)
```

Both should produce `True`.

Testing helps identify whether the program satisfies its specification.

### **Q15. What is debugging?**

Debugging is the process of identifying, locating and correcting errors in a program.

A systematic debugging process involves:

1. Observe the unexpected behaviour.
2. Identify where the error occurs.
3. Form a hypothesis about its cause.
4. Test that hypothesis.
5. Fix the problem.
6. Run tests again.

**Difference:**

- Testing asks: Does the program work correctly?
- Debugging asks: Why isn't the program working correctly?

### **What to write in your notebook**

- Defensive programming prevents and detects errors.
- Testing checks actual output against expected output.
- Debugging identifies and fixes errors.
- Specifications help establish expected behaviour.

**DSA importance: Very high.** Essential when solving coding problems, identifying edge cases and correcting incorrect algorithms.

## **6. Types of Testing**

### **Q16. What is unit testing?**

Unit testing checks individual components of a program, usually individual functions, independently.

Example:

```python
def add(a, b):
    return a + b

assert add(2, 3) == 5
assert add(0, 0) == 0
```

**Importance:** Helps identify errors in individual functions before combining them.

### **Q17. What is integration testing?**

Integration testing checks whether different components work correctly when combined.

For example, testing whether the authentication, database and application modules work together.

**Importance:** Useful when building larger projects with multiple functions and modules.

### **Q18. What is regression testing?**

Regression testing checks whether previously working functionality still works after code changes.

For example, if you fix a bug in a sorting function, rerun the previous test cases to ensure the fix hasn't introduced another bug.

**Importance:** Very useful when modifying algorithms and maintaining larger projects.

### **What to write in your notebook**

| Testing type        | Purpose                                            |
| ------------------- | -------------------------------------------------- |
| Unit testing        | Test individual components                         |
| Integration testing | Test combined components                           |
| Regression testing  | Ensure old functionality still works after changes |

**DSA importance: High.** Unit and regression testing are particularly useful when developing and refining algorithms.

## **7. Black Box and Glass Box Testing**

### **Q19. What is black box testing?**

Black box testing checks a program using its specifications without examining its internal implementation.

You provide inputs and compare the outputs against expected results.

Example: Suppose a function calculates square roots.

You can test:

| Input | Expected behaviour         |
| ----- | -------------------------- |
| 0     | Return approximately 0     |
| 25    | Return approximately 5     |
| 2     | Return approximately 1.414 |
| 0.05  | Return approximately 0.224 |

You don't need to know how the function calculates the answer.

### **Q20. What is glass box testing?**

Glass box testing designs tests by examining the internal code and its execution paths.

For example, consider:

```python
def absolute(x):
    if x < 0:
        return -x
    else:
        return x
```

You should test both branches:

- Negative input: `absolute(-5)`
- Non-negative input: `absolute(5)`

The aim is to exercise different paths through the code.

### **Q21. What is path-complete testing?**

A path-complete test suite attempts to execute every possible control-flow path through the code at least once.

However, testing every path doesn't guarantee that the program is correct.

For example, a test might execute both branches of a condition but miss an error that occurs only at a boundary value.

### **Black box vs Glass box**

| Black box                                | Glass box                         |
| ---------------------------------------- | --------------------------------- |
| Based on specifications                  | Based on implementation           |
| Doesn't require inspecting internal code | Requires inspecting internal code |
| Tests expected behaviour                 | Tests execution paths             |

### **What to write in your notebook**

- Black box testing: Test based on specifications, without examining implementation.
- Glass box testing: Test based on internal code and execution paths.
- Path-complete testing: Attempts to execute every control-flow path.
- Neither guarantees correctness; boundary cases still matter.

**DSA importance: Very high.** Helps test algorithms with normal inputs, edge cases and different branches.

## **8. How should you choose test cases?**

### **Q22. What are boundary conditions, and why should we test them?**

Boundary conditions are inputs at the edges of the expected input range.

These cases are important because programs often fail at the limits rather than with ordinary inputs.

For example, when testing a function that searches a list:

| Test case          | Example                 |
| ------------------ | ----------------------- |
| Empty list         | `[]`                    |
| Single element     | `[5]`                   |
| First element      | `[1, 2, 3]`, search `1` |
| Last element       | `[1, 2, 3]`, search `3` |
| Missing element    | `[1, 2, 3]`, search `8` |
| Duplicate elements | `[2, 2, 3]`             |

### **What to write in your notebook**

- Test normal inputs and boundary conditions.
- Include empty, single-element, large and unusual inputs where applicable.
- Test different branches and possible failure cases.

**DSA importance: Very high.** Edge-case testing is essential for coding interviews and competitive programming.

## **9. Errors in Python**

### **Q23. What are the common types of programming errors?**

MIT distinguishes between errors that Python can identify relatively easily and logical errors that require reasoning.

| Error         | Meaning                              | Example                           |
| ------------- | ------------------------------------ | --------------------------------- |
| `SyntaxError` | Invalid Python syntax                | Missing parenthesis               |
| `TypeError`   | Operation on incompatible types      | `"3" / 4`                         |
| `NameError`   | Undefined variable                   | Using `abc` without defining it   |
| `IndexError`  | Invalid sequence index               | Accessing `L[5]` when length is 3 |
| `ValueError`  | Correct type but inappropriate value | `int("hello")`                    |

### **Q24. What is a logical error?**

A logical error occurs when a program executes but produces an incorrect result because the logic is wrong.

Example:

```python
def square(x):
    return x * 2
```

This code runs without errors, but it doesn't calculate the square.

The expected implementation is:

```python
def square(x):
    return x ** 2
```

Logical errors are often harder to find because Python may not report any error.

### **What to write in your notebook**

- Syntax errors: Violations of Python syntax.
- Runtime errors: Errors occurring during execution.
- Logical errors: Program runs but produces incorrect results.
- Logical errors require careful reasoning and testing.

**DSA importance: Very high.** Most challenging DSA bugs are logical errors rather than syntax errors.

## **10. Systematic Debugging**

### **Q25. How should you approach debugging?**

MIT recommends approaching debugging scientifically.

Follow this process:

1. Observe the unexpected result.
2. Study the code and available information.
3. Form a hypothesis about the bug.
4. Test the hypothesis using a small input.
5. Use print statements or a debugger to inspect execution.
6. Fix the issue and retest.

Example:

```python
def calculate_sum(numbers):
    total = 0
    for i in range(len(numbers)):
        print("Index:", i, "Total:", total)
        total += numbers[i]
    return total
```

The `print()` statement helps you observe how the variable changes during execution.

**What to write:**

- Debug systematically rather than changing code randomly.
- Use small, reproducible test cases.
- Inspect variable values and execution flow.
- Retest after fixing a bug.

**DSA importance: Very high.** Develops the ability to independently identify and fix algorithmic mistakes.

## **11. Complete notebook revision sheet**

These are the questions I'd retain for revision.

## **Lecture 12: Important Descriptive Questions**

**List Comprehensions**

1. What is a list comprehension?
2. What is its general syntax?
3. How can it transform and filter elements?

**Functions**

4. What are default arguments?
5. What are keyword arguments?
6. What are higher-order functions?
7. What is a closure?

**Testing and Debugging**

8. What is defensive programming?
9. What is the difference between testing and debugging?
10. What are unit, integration and regression testing?
11. What is black box testing?
12. What is glass box testing?
13. What is path-complete testing?
14. Why are boundary conditions important?
15. What are syntax, runtime and logical errors?
16. How should debugging be performed systematically?

## **12. DSA importance and study priority**

| Topic                  | Importance | Your effort             |
| ---------------------- | ---------- | ----------------------- |
| List comprehensions    | High       | Understand and practise |
| Default arguments      | High       | Understand              |
| Keyword arguments      | Medium     | Understand              |
| Higher-order functions | Medium     | Understand              |
| Closures               | Low        | Basic understanding     |
| Defensive programming  | High       | Understand              |
| Unit testing           | Very high  | Practise                |
| Black box testing      | High       | Understand              |
| Glass box testing      | High       | Understand              |
| Boundary conditions    | Very high  | Practise                |
| Debugging              | Very high  | Master                  |

## **13. Practice exercises**

I'd recommend four exercises:

1. **List comprehension:** Given a list of integers, create a new list containing the squares of only the even numbers.
2. **Default arguments:** Write a function that calculates the power of a number, with the exponent defaulting to 2.
3. **Black box testing:** Design test cases for a function that finds the largest element in a list.
4. **Debugging:** Write a function containing a logical error, then identify and fix it using test cases.

Don't spend too much time on advanced closures or complicated function-returning-function examples.

## **14. Official lecture resources**

- [MIT Lecture 12 slides (PDF, 47 pages)](https://ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/mit6_100l_f22_lec12.pdf?utm_source=chatgpt.com)
- [MIT 6.100L video playlist](https://learn.mit.edu/c/unit/ocw?resource=13921&utm_source=chatgpt.com)
- [Lecture 12 finger exercise solutions](https://ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/mit6_100l_f22_ex12_sol.pdf?utm_source=chatgpt.com)

## **My recommendation**

Lecture 12 has two particularly valuable lessons for your development:

**1. Programming is not just writing code.** You need to verify that your code behaves correctly.

**2. Testing is part of problem-solving.** Before declaring an algorithm correct, challenge it with normal inputs, edge cases and unexpected inputs.

For your DSA journey, I'd give the most practice time to list comprehensions, boundary-condition testing and debugging.

You can move to Lecture 13 once you're comfortable with these fundamentals. No need to master every advanced function feature.

**Build the habit of testing your own assumptions. That's a much more valuable programming skill than memorizing syntax.** 🚀