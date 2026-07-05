# ==========================================
# QUESTION 4: String Manipulation & Basics
# ==========================================

print("=== QUESTION 4A: The type() function ===")
# Explanation: The type() function is a built-in Python function used to 
# return the exact data type of a specified object or variable.
print(f"type(10)      -> {type(10)}")       # Output: <class 'int'>
print(f"type(10.5)    -> {type(10.5)}")     # Output: <class 'float'>
print(f"type(True)    -> {type(True)}")     # Output: <class 'bool'>
print(f"type('hello') -> {type('hello')}\n") # Output: <class 'str'>


print("=== QUESTION 4B: Operator Precedence ===")
# Explanation: Operator precedence dictates the order in which mathematical operations 
# are evaluated in an expression, similar to BODMAS/PEMDAS in standard math.
# For the expression: 3 + 4 * 2 ** 2 - 1
# Step 1 (Exponents): 2 ** 2 = 4
# Step 2 (Multiplication): 4 * 4 = 16
# Step 3 (Addition): 3 + 16 = 19
# Step 4 (Subtraction): 19 - 1 = 18

result = 3 + 4 * 2 ** 2 - 1
print("Expression: 3 + 4 * 2 ** 2 - 1")
print(f"Evaluated Result: {result}\n")


print("=== QUESTION 4C: Break vs Continue ===")
# (i) Difference Explanation:
# - 'break' immediately terminates the entire loop and moves to the code outside the loop.
# - 'continue' only skips the current iteration and jumps directly back to the top of the loop for the next cycle.

print("--- (ii) Loop skipping 5 using 'continue' ---")
for i in range(1, 11):
    if i == 5:
        continue # Skips printing 5, but the loop keeps going
    print(i, end=" ")
print() 

print("\n--- (iii) Loop stopping at 5 using 'break' ---")
for i in range(1, 11):
    if i == 5:
        break # Completely kills the loop when it hits 5
    print(i, end=" ")
print("\n")