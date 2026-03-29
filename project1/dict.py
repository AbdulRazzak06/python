# Create an empty dictionary
user_info = {}

# Prompt for input for each key-value pair
name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")

# Add the key-value pairs to the dictionary
user_info['name'] = name
user_info['age'] = age
user_info['city'] = city

print("Dictionary created:", user_info)
print(user_info)
my_dict = {}

while True:
    key_input = input("Enter a key (or 'done' to finish): ")
    if key_input.lower() == 'done':
        break
    
    value_input = input(f"Enter the value for '{key_input}': ")
    my_dict[key_input] = value_input

print("Final dictionary:", my_dict)
# Example input: "name:Alice,age:30,city:New York"
user_string = input("Enter data as 'key:value,key:value,...': ")

my_dict = {}
try:
    # Split the string by commas to get key-value pairs
    pairs = user_string.split(',')
    
    for pair in pairs:
        # Split each pair by the colon to get the key and value
        key, value = pair.split(':')
        my_dict[key.strip()] = value.strip() # .strip() removes whitespace

    print("Parsed dictionary:", my_dict)

except ValueError:
    print("Invalid input format. Please use 'key:value,key:value,...'")
my_dict = {}

while True:
    key_input = input("Enter a key (or 'done' to quit): ")
    if key_input.lower() == 'done':
        break
    
    value_input = input(f"Enter a value for '{key_input}': ")
    
    try:
        # Try to convert the value to an integer
        my_dict[key_input] = int(value_input)
    except ValueError:
        # If conversion fails, store it as a string
        print(f"Warning: '{value_input}' is not a number. Storing as a string.")
        my_dict[key_input] = value_input

print("Final dictionary:", my_dict)
user_info = {'name': 'Alice', 'age': 30, 'city': 'New York'}

# get() - safe access
print(user_info.get('name'))        # Output: Alice
print(user_info.get('country', 'USA')) # Output: USA (default value)

# keys(), values(), items()
print(user_info.keys())       # Output: dict_keys(['name', 'age', 'city'])
print(user_info.values())     # Output: dict_values(['Alice', 30, 'New York'])
print(user_info.items())      # Output: dict_items([('name', 'Alice'), ('age', 30), ('city', 'New York')])
user_info = {'name': 'Alice', 'age': 30}

# update() - adding and modifying keys
new_info = {'city': 'New York', 'age': 31}
user_info.update(new_info)
print(f"After update: {user_info}")  # Output: {'name': 'Alice', 'age': 31, 'city': 'New York'}

# setdefault() - check for key and set if not present
city = user_info.setdefault('city', 'London')
country = user_info.setdefault('country', 'USA')
print(f"City: {city}")        # Output: City: New York (key already existed)
print(f"Country: {country}")  # Output: Country: USA (key was added)
print(f"Final dict: {user_info}") # Output: Final dict: {'name': 'Alice', 'age': 31, 'city': 'New York', 'country': 'USA'}
user_info = {'name': 'Alice', 'age': 31, 'city': 'New York'}

# pop() - remove and get value
age = user_info.pop('age')
print(f"Popped age: {age}")        # Output: Popped age: 31
print(f"After pop: {user_info}")   # Output: After pop: {'name': 'Alice', 'city': 'New York'}

# popitem() - remove an arbitrary item
item = user_info.popitem()
print(f"Popped item: {item}")      # Output: Popped item: ('city', 'New York') (in Python 3.7+ it removes the last item)
print(f"After popitem: {user_info}")# Output: After popitem: {'name': 'Alice'}


# clear() - remove all items
user_info.clear()
print(f"After clear: {user_info}") # Output: After clear: {}k