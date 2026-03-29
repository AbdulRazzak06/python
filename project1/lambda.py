from functools import reduce
li = [lambda arg=x: arg * 10 for x in range(1, 5)]
for i in li:
    print(i())
# Example: Check if a number is even or odd
check = lambda x: "Even" if x % 2 == 0 else "Odd"

print(check(4))
print(check(7))
# Example: Perform addition and multiplication in a single line
calc = lambda x, y: (x + y, x * y)
res = calc(3, 4)
print(res)
# Example: Filter even numbers from a list
n = [1, 2, 3, 4, 5, 6]
even = filter(lambda x: x % 2 == 0, n)
print(list(even))
# Example: Double each number in a list
a = [1, 2, 3, 4]
b = map(lambda x: x * 2, a)
print(list(b))
# Example: Find the product of all numbers in a list
a = [1, 2, 3, 4]
b = reduce(lambda x, y: x * y, a)
print(b)

# A list of dictionaries, where each dictionary represents a user
users = [
    {'name': 'Alice', 'score': 88},
    {'name': 'Bob', 'score': 95},
    {'name': 'Charlie', 'score': 72}
]

# Use a lambda function to sort the list by the 'score' key
sorted_users = sorted(users, key=lambda user: user['score'])

print(sorted_users)
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Use a lambda function to filter for numbers that are divisible by 3
divisible_by_3 = list(filter(lambda x: x % 3 == 0, numbers))

print(divisible_by_3)

words = ["hello", "world", "python", "lambda"]

# Use a lambda function to convert each word to uppercase
uppercase_words = list(map(lambda word: word.upper(), words))

print(uppercase_words)
