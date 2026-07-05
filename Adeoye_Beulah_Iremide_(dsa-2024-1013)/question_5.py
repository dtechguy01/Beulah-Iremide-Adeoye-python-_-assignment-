# ==========================================
# QUESTION 5: Functions & Slicing
# ==========================================
import math

print("=== QUESTION 5A: What is a Function? ===")
print("A 'function' in Python is a reusable block of organized code designed to perform a specific task.")
print("It only runs when it is called. You can pass data (parameters) into it, and it can return data as a result.")
print("Functions help keep code DRY (Don't Repeat Yourself) and modular.\n")


print("=== QUESTION 5B: String Slicing ===")
print("--- (i) Slicing Syntax Explanation ---")
print("Syntax: [start:stop:step]")
print("- start: The starting index where the slice begins (inclusive). Defaults to 0.")
print("- stop: The ending index where the slice stops (exclusive). Defaults to the string's length.")
print("- step: The increment between each index for the slice. Defaults to 1.\n")

print("--- (ii) Slicing the string: s = 'Python Programming' ---")
s = "Python Programming"
print(f"Original String: '{s}'")

# 1. "Python" (Starts at index 0, stops before index 6)
print(f"1. Extract 'Python'            -> {s[:6]}")

# 2. "Programming" (Starts at index 7, goes to the end)
print(f"2. Extract 'Programming'       -> {s[7:]}")

# 3. Every second character (Starts at 0, goes to the end, stepping by 2)
print(f"3. Every second character      -> {s[::2]}")

# 4. The string in reverse (Starts at the end, goes backwards by stepping -1)
print(f"4. The string in reverse       -> {s[::-1]}\n")


print("=== QUESTION 5C: Demonstrating math.pi ===")
# Writing a clean function to calculate circle metrics to show we know how to use math.pi
def calculate_circle_metrics(radius):
    """Calculates area and circumference using the imported math.pi"""
    area = math.pi * (radius ** 2)
    circumference = 2 * math.pi * radius
    return area, circumference

radius_value = 5
area_result, circ_result = calculate_circle_metrics(radius_value)

print(f"For a circle with a radius of {radius_value}:")
print(f"- Constant Pi value used: {math.pi}")
print(f"- Calculated Area: {area_result:.2f} sq units")
print(f"- Calculated Circumference: {circ_result:.2f} units\n")