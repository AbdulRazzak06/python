fruits = {"apple", "banana", "cherry"}

# add() - adds a single element
fruits.add("orange")
print(f"After add(): {fruits}")

# update() - adds multiple elements from an iterable
fruits.update(["mango", "grape"])
print(f"After update(): {fruits}")

# remove() - removes an element. Raises a KeyError if not found.
fruits.remove("banana")
print(f"After remove(): {fruits}")

# discard() - removes an element. Does NOT raise an error if not found.
fruits.discard("watermelon") # No error is raised
print(f"After discard(): {fruits}")

# pop() - removes and returns an arbitrary element
popped_fruit = fruits.pop()
print(f"Popped fruit: {popped_fruit}")
print(f"After pop(): {fruits}")


set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print(f"Set 1: {set1}")
print(f"Set 2: {set2}")
# Union (combines all unique elements)
union_set_method = set1.union(set2)
union_set_operator = set1 | set2
print(f"Union: {union_set_operator}")
print(f"Union using method: {union_set_method}")
# Output: {1, 2, 3, 4, 5, 6, 7, 8}

# Intersection (finds common elements)
intersection_set_method = set1.intersection(set2)
intersection_set_operator = set1 & set2
print(f"Intersection: {intersection_set_operator}")
print(f"Intersection using method: {intersection_set_method}")
# Output: {4, 5}

# Difference (finds elements in set1 but not in set2)
difference_set_method = set1.difference(set2)
difference_set_operator = set1 - set2
print(f"Difference (set1 - set2): {difference_set_operator}")
print(f"Difference using method: {difference_set_method}")
# Output: {1, 2, 3}

# Symmetric Difference (finds elements in either set, but not both)
symm_diff_method = set1.symmetric_difference(set2)
symm_diff_operator = set1 ^ set2
print(f"Symmetric Difference: {symm_diff_operator}")
print(f"Symmetric Difference using method: {symm_diff_method}")
# Output: {1, 2, 3, 6, 7, 8}
A = {1, 2, 3}
B = {1, 2, 3, 4, 5}
C = {6, 7, 8}

# issubset() - checks if all elements of A are in B
is_subset = A.issubset(B)
is_subset_operator = A <= B
print(f"Is A a subset of B? {is_subset}")
print(f"Is A a subset of B using operator? {is_subset_operator}")
# Output: True

# issuperset() - checks if all elements of B are in A
is_superset = B.issuperset(A)
is_superset_operator = B >= A
print(f"Is B a superset of A? {is_superset}")
print(f"Is B a superset of A using operator? {is_superset_operator}")
# Output: True

# isdisjoint() - checks if two sets have NO elements in common
is_disjoint = A.isdisjoint(C)
print(f"Do A and C have no elements in common? {is_disjoint}")
print(f"Do A and C have no elements in common using operator? {A.isdisjoint(C)}")
# Output: True
# 5. Common Set Methods
# len() - returns the number of unique elements in the set
set_length = len(fruits)
print(f"Length of fruits set: {set_length}")