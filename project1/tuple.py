# This program demonstrates the key features and operations of a Python tuple.

# 1. Tuple Creation
# A tuple of numbers
numbers_tuple = (10, 20, 30, 40, 50)
print(f"Original tuple: {numbers_tuple}")
print(f"Tuple length: {len(numbers_tuple)}")
print("-" * 30)

# 2. Indexing and Slicing
# Accessing an element by index
print(f"Element at index 0: {numbers_tuple[0]}")
# Accessing the last element using negative index
print(f"Last element: {numbers_tuple[-1]}")

# Slicing the tuple to create a new tuple
sliced_tuple = numbers_tuple[1:4] # Elements from index 1 up to (but not including) 4
print(f"Sliced tuple: {sliced_tuple}")
# print("-" * 30)

# 3. Immutability - The Key Difference
# Tuples are immutable, so you cannot change their elements.
# The following line would cause a TypeError:
# numbers_tuple[0] = 5  # This will fail!

# To "modify" a tuple, you must create a new one.
# For example, by converting it to a list, modifying it, and converting it back.
temp_list = list(numbers_tuple)
temp_list[0] = 5
new_tuple = tuple(temp_list)
print(f"New tuple after 'modification': {new_tuple}")
# print("-" * 30)

# 4. Common Operations
# Concatenation (+) - Creates a new tuple
another_tuple = ("a", "b", "c")
combined_tuple = numbers_tuple + another_tuple
print(f"Combined tuple after concatenation: {combined_tuple}")

# Repetition (*) - Creates a new tuple
repeated_tuple = ("Hello",) * 3
print(f"Repeated tuple: {repeated_tuple}")

# Membership (`in`)
print(f"Is 30 in the original tuple?: {30 in numbers_tuple}")
print(f"Is 'x' in the original tuple?: {'x' in numbers_tuple}")
# print("-" * 30)

# 5. Tuple Methods
# .count() - counts occurrences of an item
repeated_tuple_2 = (1, 2, 2, 3, 2)
count_of_2 = repeated_tuple_2.count(2)
print(f"Number of 2s in the tuple: {count_of_2}")

# .index() - finds the first index of an item
index_of_20 = numbers_tuple.index(20)
print(f"The index of 20 is: {index_of_20}")
t=()
for i in range(1,6):
    t += (i**2,)*2
print(f"Tuple created with repetition: {t}")
