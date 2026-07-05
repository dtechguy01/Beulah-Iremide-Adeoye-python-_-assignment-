# ==========================================
# QUESTION 1: DECISION MAKING & BASICS
# ==========================================

print("=== QUESTION 1A: Student Grade Classifier ===")
def classify_student_score():
    scores = []
    
    # 1. Accept scores for 5 courses using a loop
    for i in range(1, 6):
        while True:
            try:
                score = float(input(f"Enter the score for Course {i} (0-100): "))
                if 0 <= score <= 100:
                    scores.append(score)
                    break
                else:
                    print("Error: Score must be between 0 and 100.")
            except ValueError:
                print("Invalid input. Please type a number.")

    # 2. Calculate average
    average_score = sum(scores) / len(scores)

    # 3. Assign grade
    if average_score >= 70:
        grade = "A"
    elif average_score >= 60:
        grade = "B"
    elif average_score >= 50:
        grade = "C"
    elif average_score >= 45:
        grade = "D"
    elif average_score >= 40:
        grade = "E"
    else:
        grade = "F"

    # 4. Display results
    print("\n--- Grading Results ---")
    print(f"Individual scores: {scores}")
    print(f"Average score: {average_score:.2f}")
    print(f"Final Grade: {grade}\n")

# Run the grading function
classify_student_score()


print("=== QUESTION 1B: Data Structures ===")
# LIST: Ordered, mutable, allows duplicates.
frameworks = ["React", "Next.js", "Express", "React"] 
print(f"List Example: {frameworks}")

# TUPLE: Ordered, immutable (cannot be changed). Good for fixed config.
server_config = ("localhost", 8080, "production")
print(f"Tuple Example: {server_config}")

# DICTIONARY: Key-value pairs, mutable. Perfect for structured records.
developer_profile = {
    "name": "Adeoye Beulah",
    "role": "Full-Stack Developer",
    "languages": ["JavaScript", "Python", "PHP"]
}
print(f"Dictionary Example: {developer_profile['name']} is a {developer_profile['role']}")

# SET: Unordered, unindexed, no duplicate values.
unique_voters = {1001, 1002, 1003, 1001} # Notice the duplicate 1001 is removed
print(f"Set Example (Duplicates removed): {unique_voters}\n")


print("=== QUESTION 1C: Type Conversion ===")
num_int = 45
num_float = 89.99
num_str = "150"

# Int to Float and String
print(f"Int to Float: {float(num_int)} | Int to String: '{str(num_int)}'")

# Float to Int (Notice it drops the decimal, it does not round up)
print(f"Float to Int: {int(num_float)}")

# String to Int and Float
print(f"String to Int: {int(num_str)} | String to Float: {float(num_str)}\n")


print("=== QUESTION 1D: Prime Numbers (1-100) ===")
# Using loops and the 'break' control statement
for num in range(2, 101):
    is_prime = True
    # Check factors up to the square  root of the number
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break # Loop control statement stops the loop if a factor is found
            
    if is_prime:
        print(num, end=" ")
print("\n")