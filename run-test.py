# # date: 10/03/2026
# # Dictionary Comprehension

# #challenge 1
# nums = [1,2,3,4,5]

# result = {n: n*10 for n in nums if n % 2 != 0}

# print(result)

# # output: {1:10, 3:30, 5:50}

# # equivalent loop code
# for n in nums:
#     if n % 2 != 0:
#         result[n] = n * 10

# #challenge 2
# nums = [1,2,3,4,5]

# result = {n: [i for i in range(n)] for n in nums if n % 2 == 0}

# print(result)

# #ouput: {2: [0,1], 4:[0,1,2,3]}

# #equivalent loop code

# result = {}

# for n in nums:
#     if n % 2 == 0:
#         result[n] = []
#         for i in range(n):
#             result[n].append(i)

# # Set Comprehension

# #Challenge 1

# nums = [1,2,3,4,5,6]

# result = {n for n in nums if n % 3 == 0}

# print(result)

# # output: {3,6}

# result = set()
# for n in nums:
#     if n % 3 == 0:
#         result.add(n)


# nums = [1,2,3]

# g = (n*10 for n in nums)

# print(list(g))
# print(list(g))

# g = (i for i in range(5))

# print(next(g))
# print(next(g))
# print(list(g))


nums = [1,2,3]

g1 = (n*2 for n in nums)
g2 = (n+1 for n in g1)

print(list(g2))

g1 = 2,4,6

#ouput: [3,5,7]
