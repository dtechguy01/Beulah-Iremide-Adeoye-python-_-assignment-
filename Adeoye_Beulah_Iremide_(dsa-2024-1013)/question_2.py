# ==========================================
# QUESTION 2: FILE HANDLING & OOP
# ==========================================
import os

print("=== QUESTION 2A: File Handling ===")

def count_file_words():
    input_file = "dsa_notes.txt"
    output_file = "word_count_result.txt"
    
    try:
        # Attempt to read the file
        with open(input_file, 'r') as file:
            content = file.read()
            words = content.split()
            word_count = len(words)
            
        # Write the result to a new file
        with open(output_file, 'w') as file:
            file.write(f"The file '{input_file}' contains exactly {word_count} words.\n")
            
        print(f"Success! Found {word_count} words. Result saved to '{output_file}'.\n")
        
    except FileNotFoundError:
        # Handling the exception when the file does not exist
        print(f"EXCEPTION CAUGHT: The file '{input_file}' does not exist.")
        print(f"Please create a text file named '{input_file}' in your folder and try again.\n")

# Run the file handler
count_file_words()


print("=== QUESTION 2B & 2C: OOP & Inheritance ===")

# 2B: Implement the base Student class
class Student:
    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks # Expecting a list of scores

    def calculate_grade(self):
        """Calculates average and returns a grade"""
        if not self.marks:
            return "F"
            
        average = sum(self.marks) / len(self.marks)
        
        if average >= 70: return "A"
        elif average >= 60: return "B"
        elif average >= 50: return "C"
        elif average >= 45: return "D"
        elif average >= 40: return "E"
        else: return "F"
        
    def display_info(self):
        print(f"Name: {self.name} | Roll No: {self.roll_number}")
        print(f"Grade: {self.calculate_grade()}")


# 2C: Extend the class with inheritance
class GraduateStudent(Student):
    def __init__(self, name, roll_number, marks, research_topic):
        # super() inherits attributes from the parent Student class
        super().__init__(name, roll_number, marks)
        self.research_topic = research_topic
        
    def display_info(self):
        # Override method to include the research topic
        super().display_info()
        print(f"Research Topic: {self.research_topic}")


# --- Instantiating Objects ---

print("--- Undergraduate Record ---")
undergrad = Student("David Adeoluwa", "NADSAS/2026/045", [65, 70, 68, 72, 60])
undergrad.display_info()

print("\n--- Graduate Record ---")
grad_student = GraduateStudent(
    name="Adeoye Beulah Iremide", 
    roll_number="DSA/PG/2026/001", 
    marks=[85, 90, 88, 92, 95], 
    research_topic="Development of an AI-Based Study Platform and CBT Generator"
)
grad_student.display_info()
print()