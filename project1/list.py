# This program demonstrates the key features and operations of a Python list.

# 1. List Creation
# A list of mixed data types
my_list = ["apple", "banana", "cherry", 10, 20.5]
print(f"Original list: {my_list}")
print(f"List length: {len(my_list)}")
# print("-" * 30)

# 2. Indexing and Slicing
print(f"Element at index 0: {my_list[0]}")
print(f"Last element (using negative index): {my_list[-1]}")
print(f"Slice from index 1 to 4: {my_list[1:4]}") # Note: end index is exclusive
# print("-" * 30)

# 3. Modifying the list (Mutability)
# Change an element by index
my_list[2] = "grape"
print(f"List after changing item at index 2: {my_list}")

# Add an element to the end using append()
my_list.append("kiwi")
print(f"List after appending 'kiwi': {my_list}")

# Insert an element at a specific position
my_list.insert(1, "orange")
print(f"List after inserting 'orange' at index 1: {my_list}")

# Extend the list with another list
another_list = [100, 200]
my_list.extend(another_list)
print(f"List after extending with another list: {my_list}")
# print("-" * 30)

# 4. Removing elements
# Remove by value
my_list.remove("kiwi")
print(f"List after removing 'kiwi': {my_list}")

# Remove by index using pop()
removed_item = my_list.pop(1) # Removes 'orange'
print(f"List after popping item at index 1: {my_list}")
print(f"The item that was removed is: {removed_item}")

# Remove by index using del
del my_list[0] # Removes 'apple'
print(f"List after deleting item at index 0: {my_list}")

# Clear the list
my_list.clear()
print(f"List after clearing all items: {my_list}")
# print("-" * 30)

# 5. Other useful methods
# Create a new list for sorting and reversing
sortable_list = [5, 2, 8, 1, 9]
print(f"Original sortable list: {sortable_list}")

# sort() sorts in-place
sortable_list.sort()
print(f"List after sorting: {sortable_list}")

# reverse() reverses in-place
sortable_list.reverse()
print(f"List after reversing: {sortable_list}")

# count()
count_of_one = sortable_list.count(1)
print(f"Number of times 1 appears in the list: {count_of_one}")

# index()
index_of_five = sortable_list.index(5)
print(f"The first index of 5 is: {index_of_five}")
my_list.insert(0, ["apple", "banana"])
print(f"List after inserting ['apple', 'banana']: {my_list}")
my_list.insert(1,"[10,20.5]")
print(f"List after inserting '[10,20.5]' at index 1: {my_list}")