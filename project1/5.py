def push(stack):
    item = input("Enter the element to push: ")
    stack.append(item)
    print(f"{item} was pushed to the stack.")

def pop_item(stack):
    if not stack:
        print("Stack Underflow: The stack is empty.")
    else:
        item = stack.pop()
        print(f"Popped element: {item}")

def search(stack):
    if not stack:
        print("Cannot search in an empty stack.")
        return
        
    item = input("Enter element to search for: ")
    if item in stack:
        print(f"Result: Found '{item}' in the stack. ")
    else:
        print(f"Result: '{item}' was not found in the stack.")

def is_empty(stack):
    if not stack:
        print("The stack is EMPTY.")
    else:
        print("The stack is NOT empty.")

def display(stack):
    if not stack:
        print("Stack is empty.")
    else:
        print("Current Stack (Top to Bottom):")
        for item in reversed(stack):
            print(f"| {item} |")
        print("-------")

stack = []

while True:
    print("0.exit \n1.push \n2.pop \n3.search \n4.IsEmpty \n5.Display")
    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            push(stack)
        elif choice == 2:
            pop_item(stack)
        elif choice == 3:
            search(stack)
        elif choice == 4:
            is_empty(stack)
        elif choice == 5:
            display(stack)
        elif choice == 0:
            print("Exiting.")
            break
        else:
            print("Invalid choice. Please try again.")
    except ValueError:
        print("Invalid input. Please enter a number.")