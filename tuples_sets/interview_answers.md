
# Interview Answers

## Q1 — Tuple Mutability Trap

t = ([1,2], [3,4])

We CAN run:
t[0][0] = 99

Why?

The tuple itself is immutable, meaning we cannot change the references inside it.
Example (NOT allowed):

t[0] = [9,9]

However, the objects inside the tuple are lists, and lists are mutable.
So we are modifying the list, not the tuple.

This reveals:
Tuple immutability means the container cannot change,
but mutable objects inside it can still change.

---

## Q2 — Duplicate Detection

def find_duplicates(lst):
    seen = set()
    duplicates = set()

    for item in lst:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)

    return duplicates

Time complexity: O(n)

---

## Q3 — Debug Problem

Buggy function:

def unique_to_each(a, b):
    result = set(a) - set(b)
    return list(result)

Problem:
It only finds elements unique to list A.

Expected behavior:
We want elements unique to BOTH lists.

Correct solution:

def unique_to_each(a, b):
    return list(set(a) ^ set(b))

Explanation:

^ is symmetric difference.

Example:

unique_to_each([1,2,3], [3,4,5])

Result:
[1,2,4,5]
