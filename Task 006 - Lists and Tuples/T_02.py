# Store Inventory Update

inventory = [
    "apple",
    "banana",
    "orange",
    "apple",
    "kiwi",
    "apple"
]
new_items = ["mango", "grape"]

# 1 Count "apple" with .count()

count_apple = inventory.count("apple")
print(count_apple)

# 2 Find the first "orange" index

index_orange = inventory.index("orange")
print(index_orange)

# 3 Add new_items with .extend()

inventory.extend(new_items)

# 4 Print inventory[::-1]

print(inventory[::-1])