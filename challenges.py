# Challenge 1 — Basic Transformation
# nums = [3, 5, 7, 9]

# Create a list:

# [6, 10, 14, 18]

# Rules:
# Use list comprehension
# Multiply every number by 2.

nums = [3, 5, 7, 9]

result = [n * 2 for n in nums]

print(result)


# Challenge 2 — Filtering
# nums = [1,2,3,4,5,6,7,8]

# Create:
# [2,4,6,8]

# Rules:
# List comprehension
# Only even numbers.

nums = [1,2,3,4,5,6,7,8]

result = [n for n in nums if n % 2 == 0]

print(result)


# Challenge 3 — Dictionary Mapping
# nums = [1,2,3,4]

# Create:

# {
#  1:1,
#  2:4,
#  3:9,
#  4:16
# }

# Rules:
# Dictionary comprehension
# key = number
# value = square

nums = [1,2,3,4]

result = {n : n*n for n in nums}

print(result)


# Challenge 4 — Nested Comprehension (Important)

# Given:

# matrix = [
#     [1,2],
#     [3,4],
#     [5,6]
# ]

# Create:
# [1,2,3,4,5,6]

# Rules:
# Single comprehension
# Flatten the matrix.

matrix = [
    [1,2],
    [3,4],
    [5,6]
]

result = [n for row in matrix for n in row]

print(result)

# Challenge 5 — Filter + Transform
# nums = [1,2,3,4,5,6]

# Create:

# [20, 40, 60]

# Rules:
# Only even numbers
# Multiply by 10
# One comprehension

nums = [1,2,3,4,5,6]

result = [n*10 for n in nums if n % 2 == 0]

print(result)

# Challenge 6 — Advanced (Very Real-World)

# Given:

# users = [
#     {"name": "Alice", "age": 25},
#     {"name": "Bob", "age": 17},
#     {"name": "Charlie", "age": 30}
# ]

# Create:
# ["Alice", "Charlie"]

# Rules:
# Only users age >= 18
# Use list comprehension


users = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 17},
    {"name": "Charlie", "age": 30}
]

result = [u["name"] for u in users if u["age"] >= 18]

print(result)