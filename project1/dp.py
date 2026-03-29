def fib_top_down(n):
    """Calculates F(n) using a top-down approach with memoization."""
    
    # A cache to store the results of subproblems
    memo = {}

    def solve(num):
        # If the result is already cached, return it
        if num in memo:
            return memo[num]
        
        # Base cases for the recursion
        if num <= 1:
            return num

        # Compute, cache, and return the result
        result = solve(num - 1) + solve(num - 2)
        memo[num] = result
        return result

    return solve(n)

# --- Usage ---
fib_number = 10
print(f"Top-Down F({fib_number}): {fib_top_down(fib_number)}")

def fib_bottom_up(n):
    """Calculates F(n) using a bottom-up approach with tabulation."""
    
    # Handle the base cases
    if n <= 1:
        return n

    # Create a table to store results up to n
    dp_table = [0] * (n + 1)
    dp_table[1] = 1 # Set the second element to 1

    # Loop from 2 up to n, filling the table
    for i in range(2, n + 1):
        dp_table[i] = dp_table[i - 1] + dp_table[i - 2]
    
    # The final answer is at the end of the table
    return dp_table[n]

# --- Usage ---
fib_number = 10
print(f"Bottom-Up F({fib_number}): {fib_bottom_up(fib_number)}")

def print_fib_top_down(n):
    """Prints the Fibonacci series using a top-down approach."""
    
    memo = {} # Cache to store results

    def solve(num):
        if num in memo:
            return memo[num]
        if num <= 1:
            return num
        
        result = solve(num - 1) + solve(num - 2)
        memo[num] = result
        return result

    print("Top-Down Fibonacci Series:")
    for i in range(n):
        print(solve(i), end=" ")
    print()

def print_fib_bottom_up(n):
    """Prints the Fibonacci series using a bottom-up approach."""
    
    a, b = 0, 1
    
    print("Bottom-Up Fibonacci Series:")
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()
# --- Define both functions first (code from above) ---

def print_fib_top_down(n):
    memo = {}
    def solve(num):
        if num in memo: return memo[num]
        if num <= 1: return num
        result = solve(num - 1) + solve(num - 2)
        memo[num] = result
        return result
    print("Top-Down Fibonacci Series:")
    for i in range(n):
        print(solve(i), end=" ")
    print()

def print_fib_bottom_up(n):
    a, b = 0, 1
    print("Bottom-Up Fibonacci Series:")
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()

# --- Now, call them ---
num_terms = 10
print_fib_top_down(num_terms)
print_fib_bottom_up(num_terms)

def find_min_cost(weights):
    n = len(weights)

    if n <= 2:
        return min(weights) if n > 0 else 0

    first_cost = weights[0]
    second_cost = weights[1]

    for i in range(2, n):
        current_cost = weights[i] + min(first_cost, second_cost)
        first_cost = second_cost
        second_cost = current_cost
        
    return min(first_cost, second_cost)

# --- Example Usage ---
step_weights = [10, 20, 5, 15, 25]
min_total_cost = find_min_cost(step_weights)

print(f"The weights on the steps are: {step_weights}")
print(f"The minimum cost to reach the top is: {min_total_cost}")

import math

def count_valid_parentheses(n):
    if n % 2 != 0:
        return 0
        
    pairs = n // 2
    per=math.perm()
    combinations = math.comb(n, pairs)
    catalan_number = combinations // (pairs + 1)
    
    return catalan_number

# --- Example Usage ---
print(f"For n = 4 characters, combinations: {count_valid_parentheses(4)}")
print(f"For n = 5 characters, combinations: {count_valid_parentheses(5)}")
print(f"For n = 6 characters, combinations: {count_valid_parentheses(6)}")
print(f"For n = 8 characters, combinations: {count_valid_parentheses(8)}")