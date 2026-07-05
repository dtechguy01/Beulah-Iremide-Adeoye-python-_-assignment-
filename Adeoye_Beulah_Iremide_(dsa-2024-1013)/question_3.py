# ==========================================
# QUESTION 3: NumPy Practice
# ==========================================
import numpy as np

print("=== QUESTION 3: NumPy Manipulations ===")

# 3a. Create a NumPy array of shape (5,5) with random integers between 1-100
# Setting a seed ensures your random numbers stay exactly the same every time you run it!
np.random.seed(42) 
matrix_array = np.random.randint(1, 101, size=(5, 5))
print("\n--- 3a. Original (5,5) Array ---")
print(matrix_array)

# 3b. Indexing, Slicing, Boolean Indexing, and Transposing
print("\n--- 3b. Array Operations ---")

# Indexing and Slicing: Extracting the inner 3x3 block of the matrix
inner_slice = matrix_array[1:4, 1:4]
print("1. Slicing (Extracting the inner 3x3 matrix):")
print(inner_slice)

# Boolean indexing: Filtering out only the values greater than 50
greater_than_50 = matrix_array[matrix_array > 50]
print("\n2. Boolean Indexing (Only values > 50):")
print(greater_than_50)

# Transposing: Flipping rows and columns
transposed_array = matrix_array.T
print("\n3. Transposed Array:")
print(transposed_array)

# 3c. Universal functions (Square root, Mean, and Standard Deviation)
print("\n--- 3c. Universal Functions ---")

# Square root of the array (rounded to 2 decimal places for a clean display)
sqrt_array = np.round(np.sqrt(matrix_array), 2)
print("1. Square Root Array (First 2 rows shown for brevity):")
print(sqrt_array[0:2])

# Mean (average) of the entire array
mean_value = np.mean(matrix_array)
print(f"\n2. Mean (Average) of the array: {mean_value:.2f}")

# Standard Deviation of the entire array
std_value = np.std(matrix_array)
print(f"3. Standard Deviation of the array: {std_value:.2f}\n")