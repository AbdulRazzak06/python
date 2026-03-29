# l = list(map(int, input("Enter up to 5 numbers separated by spaces: ").split()[:5]))
# print(l)
# print(f"g << 1 (Left Shift): {g << 1}") # 1010 (decimal 10)
# 1. Arithmetic Operators
# Used to perform basic mathematical operations.
print("--- 1. Arithmetic Operators ---")
a = 15
b = 4

print(f"a + b = {a + b}")  # Addition
print(f"a - b = {a - b}")  # Subtraction
print(f"a * b = {a * b}")  # Multiplication
print(f"a / b = {a / b}")  # Division
print(f"a % b = {a % b}")  # Modulus (remainder)
print(f"a ** b = {a ** b}") # Exponentiation
print(f"a // b = {a // b}") # Floor division (rounds down to the nearest whole number)
print("\n")


# 2. Assignment Operators
# Used to assign values to variables.
print("--- 2. Assignment Operators ---")
x = 10
print(f"Initial value of x: {x}")
x += 5  # x = x + 5
print(f"x after x += 5: {x}")
x *= 2  # x = x * 2
print(f"x after x *= 2: {x}")
print("\n")


# 3. Comparison Operators
# Used to compare two values. They always return a Boolean (True or False).
print("--- 3. Comparison Operators ---")
c = 10
d = 20

print(f"c == d: {c == d}")  # Equal to
print(f"c != d: {c != d}")  # Not equal to
print(f"c > d: {c > d}")   # Greater than
print(f"c < d: {c < d}")   # Less than
print(f"c >= d: {c >= d}")  # Greater than or equal to
print(f"c <= d: {c <= d}")  # Less than or equal to
print("\n")


# 4. Logical Operators
# Used to combine conditional statements.
print("--- 4. Logical Operators ---")
e = 10
print(f"e > 5 and e < 15: {e > 5 and e < 15}") # 'and' returns True if both are true
print(f"e < 5 or e > 15: {e < 5 or e > 15}")  # 'or' returns True if at least one is true
print(f"not(e > 5 and e < 15): {not(e > 5 and e < 15)}") # 'not' reverses the result
print("\n")


# 5. Identity Operators
# Used to compare the memory location of two objects.
print("--- 5. Identity Operators ---")
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print(f"list1 is list2: {list1 is list2}")  # False, they are different objects in memory
print(f"list1 is list3: {list1 is list3}")  # True, they point to the same object
print(f"list1 is not list2: {list1 is not list2}") # True
print("\n")


# 6. Membership Operators
# Used to test if a sequence contains a value.
print("--- 6. Membership Operators ---")
my_string = "hello world"
my_list = ["apple", "banana", "cherry"]

print(f"'h' in my_string: {'h' in my_string}")
print(f"'z' in my_string: {'z' in my_string}")
print(f"'banana' not in my_list: {'banana' not in my_list}")
print("\n")


# 7. Bitwise Operators
# Used to perform operations on the binary representations of numbers.
print("--- 7. Bitwise Operators ---")
g = 5    # Binary: 0101
h = 3    # Binary: 0011

print(f"g & h (AND): {g & h}")  # 0001 (decimal 1)
print(f"g | h (OR): {g | h}")   # 0111 (decimal 7)
print(f"g ^ h (XOR): {g ^ h}")  # 0110 (decimal 6)
print(f"~g (NOT): {~g}")      # -6
print(f"g << 1 (Left Shift): {g << 1}") # 1010 (decimal 10)
print(f"g >> 1 (Right Shift): {g >> 1}") # 0010 (decimal 2)
