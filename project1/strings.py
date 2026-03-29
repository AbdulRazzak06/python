# 1. String Creation
my_string = "Hello, Python!,"
multi_line_string = """
This is a detailed
example of strings.
"""
print(f"Original String: '{my_string}'")
print(f"Multi-line String: {multi_line_string}")
# print("-" * 30)

# 2. Key Properties: Immutability, Indexing, and Slicing
# Getting the length of the string
print(f"Length of the string: {len(my_string)}")

# Indexing to access a single character
print(f"Character at index 0: {my_string[0]}")
print(f"Character at index -1 (last character): {my_string[-1]}")

# Slicing to get a substring
print(f"Slice from index 7 to 13: {my_string[7:14]}") # 'Python!'
print(f"Slice from the beginning to index 5: {my_string[:5]}") # 'Hello'
print(f"Slice from index 7 to the end: {my_string[7:]}") # 'Python!'
print(f"Every second character: {my_string[::2]}") # 'Hlo yhn'

# Example of immutability - this would cause an error:
# my_string[0] = 'h' # TypeError: 'str' object does not support item assignment
print("-" * 30)
print(my_string[-1::-1])  # Reversing the string using slicing

# 3. Common Operations
# Concatenation (+)
greeting = "Hi"
name = "Alice"

full_message = greeting + ", " + name + "!"
print(f"Concatenated string: {full_message}")

# Repetition (*)
star_line = "*" * 5
print(f"Repeated string: {star_line}")

# Membership (`in`)
print(f"Is 'Python' in my_string?: {'Python' in my_string}")
print(f"Is 'Java' in my_string?: {'Java' in my_string}")
print("-" * 30)

# 4. Common String Methods
# Creating a new string with whitespace
padded_string = "   Some text here.   "
s=padded_string.rstrip() 
print(f"'{s}'") # .rstrip() removes trailing whitespace
# .strip() to remove whitespace
stripped_string = padded_string.strip()
print(f"Original with whitespace: '{padded_string}'")
print(f"After .strip(): '{stripped_string}'")

# .upper() and .lower()
upper_string = stripped_string.upper()
lower_string = stripped_string.lower()
print(f"Uppercase: {upper_string}")
print(f"Lowercase: {lower_string}")

# .replace()
new_string = my_string.replace("Python", "World")
print(f"After .replace(): {new_string}")

# .split() - returns a list
sentence = "This is a sample sentence"
word_list = sentence.split()
print(f"Original sentence: '{sentence}'")
print(f"After .split(): {word_list}")

# .join() - takes a list and returns a string
new_sentence = "_".join(word_list)
print(f"After .join(): {new_sentence}")

# .find() and .count()
position = my_string.find("Python")
count_o = my_string.count("o")
print(f"The word 'Python' starts at index: {position}")
print(f"The letter 'o' appears this many times: {count_o}")

# .startswith() and .endswith()
print(f"Does it start with 'Hello'?: {my_string.startswith('Hello')}")
print(f"Does it end with '!'?: {my_string.endswith('!')}")
l = [1, 2, 3, 4, 5]
output_string = "-".join(map(str, l))
print(output_string)
for i in l:
    print(i, end="-")
n=sorted(name)
print(f"\nSorted name: {'-'.join(n)}")
l = [1, 2, 3, 4, 5]
output_string = "-".join(map(str, l))
print(output_string)