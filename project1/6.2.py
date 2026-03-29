# # print("--- 6. Membership Operators ---")
# # my_string = "hello world"
# # my_list = ["apple", "banana", "cherry"]

# # print(f"'h' in my_string: {'h' in my_string}")
# # print(f"'z' in my_string: {'z' in my_string}")
# # print(f"'banana' not in my_list: {'banana' not in my_list}")
# # print("\n")
# print("-" * 30)
greeting = "Hi"
name = "Alice"
full_message = greeting + ", " + name + "!"
print(f"Concatenated string: {full_message}")
padded_string = "   Some text here.   "
my_string = "Hello, Python!"
# .strip() to remove whitespace
stripped_string = padded_string.strip()
print(f"Original with whitespace: '{padded_string}'")
print(f"After .strip(): '{stripped_string}'")
new_string = my_string.replace("Python", "World")
print(f"After .replace(): {new_string}")
# .upper() and .lower()
upper_string = stripped_string.upper()
lower_string = stripped_string.lower()
print(f"Uppercase: {upper_string}")
print(f"Lowercase: {lower_string}")