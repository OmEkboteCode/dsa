# **MIT 6.100L, Lecture 14: Dictionaries**

### Extremely High DSA Importance • Study & Q&A Notes

A **dictionary** stores information as **key-value pairs**. Instead of locating an item by numerical index position, you look it up directly using a meaningful **key**.

For DSA and algorithm design, dictionaries are the foundation of **hash maps / hash tables**, **frequency counting**, **grouping**, and **average $O(1)$ lookups**.

---

## **1. What Is a Dictionary?**

### **Q1. What is a dictionary in Python?**

A **dictionary** is a mutable collection of **key-value pairs**:

* **Key:** Unique identifier used to look up an entry.
* **Value:** Data associated with that key.

```python
grades = {"Ana": "B", "Matt": "A", "John": "B"}
```

Here `"Ana"` is a key and `"B"` is its associated value.

> **What to write in your notebook:**
> * Dictionary stores `key: value` pairs.
> * Keys are unique; values can repeat.
> * Dictionaries are mutable.
> 
> 
> **DSA importance: Very high.** Essential whenever mapping identifiers, elements, or states to associated values.

---

## **2. Creating and Accessing Dictionaries**

### **Q2. How do we create a dictionary?**

Use curly braces `{}` with `key: value` pairs separated by commas, or `{}` for an empty dictionary:

```python
student = {"name": "Om", "age": 19, "branch": "CSE"}
empty_dict = {}
```

### **Q3. How do we access a dictionary value?**

Index by key using square brackets `d[key]`:

```python
grades = {"Ana": "B", "John": "A"}
print(grades["John"])  # A
```

If `key` is not in the dictionary, `d[key]` raises a `KeyError`.

> **What to write in your notebook:**
> * Create: `d = {"key": value}` or `d = {}`.
> * Access: `d[key]` (raises `KeyError` if missing).
> 
> 
> **DSA importance: Very high.** Direct key lookup underpins hash-map algorithms.

---

## **3. Dictionary Operations**

### **Q4. How do we add or update entries?**

Assign to `d[key]`:

```python
grades = {"Ana": "B", "John": "A"}
grades["Om"] = "A"  # adds new key
grades["Ana"] = "A"  # updates existing key
```

### **Q5. How do we delete an entry?**

Use `del d[key]`:

```python
del grades["John"]
```

### **Q6. How do we check membership (`in`)?**

Use `key in d`—membership checks **keys**, not values:

```python
grades = {"Ana": "B", "John": "A"}
print("Ana" in grades)  # True
print("Sam" in grades)  # False
print("B" in grades)  # False
```

| Operation | Syntax | Effect |
| --- | --- | --- |
| Add / Update | `d[k] = v` | Inserts `k: v` or overwrites `v` |
| Delete | `del d[k]` | Removes key `k` (`KeyError` if absent) |
| Key check | `k in d` | Returns `True` if `k` is a key in `d` |
| Size | `len(d)` | Returns number of key-value pairs |

> **DSA importance: Very high.** Frequent key checks and updates drive two-sum, seen-set, and frequency patterns.

---

## **4. Iterating Over Dictionaries**

### **Q7–Q9. Keys, Values, and Items**

* Iterating directly over `d` yields **keys**.
* `d.values()` yields **values**.
* `d.items()` yields `(key, value)` pairs.

```python
grades = {"Ana": "B", "John": "A"}

for key in grades:
    print(key)

for value in grades.values():
    print(value)

for key, value in grades.items():
    print(key, value)
```

> **What to write in your notebook:**
> * `for k in d:` iterates keys.
> * `for v in d.values():` iterates values.
> * `for k, v in d.items():` unpacks key-value pairs.
> 
> 
> **DSA importance: High.** Standard pattern for scanning frequency tables, adjacency maps, and group aggregates.

---

## **5. Hashable Keys, Values, and Mutability**

### **Q10–Q11. Why must keys be hashable?**

Python hashes keys into an integer bucket index so lookups stay fast. If a key mutated after insertion, its hash position would break—so keys must be **hashable** (immutable types like `int`, `float`, `str`, `bool`, and tuples of hashable items). Lists and dictionaries are unhashable and cannot be keys. Values can be any type (lists, dicts, tuples, numbers).

```python
valid_keys = {(1, 2): "coordinate", "tag": [10, 20]}

```

### **Q12–Q13. Mutability, Aliasing, and Shallow Copying**

Dictionaries are mutable:

* `b = a` creates an **alias** to the same dictionary object.
* `b = a.copy()` creates a **shallow copy** (separate top-level dictionary; nested mutable values like lists or inner dicts are still shared).

> **DSA importance: Extremely high.** Tuple keys `(i, j)` or state tuples are common in DP/memoization/grid problems, and aliasing/shallow-copy rules prevent subtle bugs.

---

## **6. Nested Dictionaries**

### **Q14. How do nested dictionaries work?**

A dictionary can map keys to other dictionaries (or lists/dicts), accessed by chaining keys:

```python
students = {
    "Ana": {"marks": [90, 85], "grade": "A"},
    "Bob": {"marks": [80, 75], "grade": "B"},
}
print(students["Ana"]["grade"])  # A
print(students["Bob"]["marks"][0])  # 80

```

> **DSA importance: High.** Useful for structured records, weighted graphs, and grouped state tables.

---

## **7. Frequency Counting Pattern**

### **Q15. How do we count frequencies with a dictionary?**

Check if the element exists in the frequency map; increment if present, or initialize to `1`:

```python
words = ["apple", "banana", "apple", "orange", "banana", "apple"]
frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1
```

This core idiom powers duplicate detection, mode/most-frequent-element queries, character counts, and anagram checks.

> **DSA importance: Extremely high.** Master this pattern first before moving on to advanced dictionary tricks.

---

## **8. List vs. Dictionary & Complexity**

### **Q16. List vs. Dictionary**

| Aspect | List | Dictionary |
| --- | --- | --- |
| Structure | Ordered sequence of elements | Collection of `key: value` pairs |
| Lookup | By integer index (`L[i]`) | By hashable key (`d[k]`) |
| Duplicates | Elements can repeat | Keys must be unique |
| Mutability | Mutable | Mutable |

### **Time Complexity**

| Operation | Average Case | Worst Case |
| --- | --- | --- |
| Key lookup `d[k]` / `k in d` | $O(1)$ | $O(n)$ |
| Insert / Update `d[k] = v` | $O(1)$ | $O(n)$ |
| Delete `del d[k]` | $O(1)$ | $O(n)$ |

> **DSA importance: Extremely high.** Average $O(1)$ key operations turn $O(n^2)$ nested scans into $O(n)$ linear passes in many array and string problems.

---

## **9. Study Priority & Practice Plan**

| Topic | Priority | Target Action |
| --- | --- | --- |
| Creating, accessing, updating `d` | Must master | Code and trace `KeyError` vs `in` |
| Iterating with `items()`, `values()`, keys | Must master | Practice unpacking `(k, v)` |
| Hashable keys & mutability/aliasing | Must master | Test tuple keys & `.copy()` |
| Frequency counting | Must master | Write from scratch without looking |
| Nested dictionaries | Understand well | Access/update nested fields |
| Hashing internals | Understand concept | Know average $O(1)$ vs worst $O(n)$ |

**Recommended practice set:**

1. Create a dictionary of 5 students and their marks.
2. Count element frequencies in a list.
3. Find the most frequent element in a list using a dictionary.
4. Check whether two strings are anagrams using frequency dictionaries.
5. Compute average marks from a dictionary of students and marks.

Once you are comfortable with frequency counting and key lookups here, **Lecture 15 (Recursion)** introduces recursive problem decomposition.