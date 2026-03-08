
import timeit

"""
frozenset Explanation

A frozenset is an immutable version of a set in Python.
Once created, elements cannot be added or removed.

Difference:
set -> mutable (can change)
frozenset -> immutable (cannot change)

Why use frozenset?
Because it is immutable, it can be used as a dictionary key or stored inside other sets.

Real-world use:
Example: product bundle combinations where the combination itself should never change.
"""

# 2️⃣ Bundle Discount System

bundle_discounts = {
    frozenset({'Electronics','Books'}): 10,
    frozenset({'Clothing','Home'}): 15,
}

# 3️⃣ Bundle Checker Function

def check_bundle_discount(cart):
    categories = {product.category for product in cart}

    for bundle, discount in bundle_discounts.items():
        if bundle.issubset(categories):
            return discount

    return 0


# 4️⃣ Performance Benchmark

set_time = timeit.timeit("set([1,2,3,4])", number=100000)
frozenset_time = timeit.timeit("frozenset([1,2,3,4])", number=100000)

print("Set creation time:", set_time)
print("Frozenset creation time:", frozenset_time)

"""
Typical observation:
set creation is slightly faster because frozenset requires immutability guarantees.
But the difference is usually very small.
"""
