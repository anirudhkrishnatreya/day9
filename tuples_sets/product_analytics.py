
from collections import namedtuple

# 1️⃣ Define Named Tuple
Product = namedtuple("Product", ["id", "name", "category", "price"])

# 2️⃣ Product Catalog (15 products, 4 categories)
catalog = [
    Product(1, "Laptop", "Electronics", 75000),
    Product(2, "Smartphone", "Electronics", 45000),
    Product(3, "Headphones", "Electronics", 3000),
    Product(4, "Smartwatch", "Electronics", 12000),

    Product(5, "T-Shirt", "Clothing", 800),
    Product(6, "Jeans", "Clothing", 2000),
    Product(7, "Jacket", "Clothing", 3500),
    Product(8, "Sneakers", "Clothing", 4000),

    Product(9, "Clean Code", "Books", 600),
    Product(10, "Python Crash Course", "Books", 700),
    Product(11, "Atomic Habits", "Books", 500),
    Product(12, "Deep Learning", "Books", 900),

    Product(13, "Blender", "Home", 2500),
    Product(14, "Coffee Maker", "Home", 3500),
    Product(15, "Desk Lamp", "Home", 1500),
]

# 3️⃣ Customer carts (sets)
customer_1_cart = {catalog[0], catalog[4], catalog[8], catalog[12]}
customer_2_cart = {catalog[0], catalog[5], catalog[9], catalog[13]}
customer_3_cart = {catalog[0], catalog[6], catalog[10], catalog[12]}
customer_4_cart = {catalog[0], catalog[7], catalog[11], catalog[14]}
customer_5_cart = {catalog[0], catalog[4], catalog[9], catalog[12]}

all_carts = [customer_1_cart, customer_2_cart, customer_3_cart, customer_4_cart, customer_5_cart]

# 4️⃣ Shopping Behaviour Analysis

# (a) Bestsellers - in ALL carts
bestsellers = set.intersection(*all_carts)

# (b) Catalog Reach - in ANY cart
catalog_reach = set.union(*all_carts)

# (c) Exclusive purchases - only customer 1
others = set.union(customer_2_cart, customer_3_cart, customer_4_cart, customer_5_cart)
exclusive_customer1 = customer_1_cart - others


# 5️⃣ Product Recommendation
def recommend_products(customer_cart, all_carts):
    all_products = set.union(*all_carts)
    return all_products - customer_cart


# 6️⃣ Category Summary
def category_summary():
    summary = {}
    for product in catalog:
        summary.setdefault(product.category, set()).add(product.name)
    return summary


if __name__ == "__main__":
    print("Bestsellers:", bestsellers)
    print("Catalog Reach:", catalog_reach)
    print("Exclusive to Customer 1:", exclusive_customer1)
    print("Recommendations:", recommend_products(customer_1_cart, all_carts))
    print("Category Summary:", category_summary())
