# ==========================================
# QUESTION 7: Object-Oriented Classification
# ==========================================

class Student:
    def __init__(self, name, matric_number, department, level, cgpa):
        self.name = name
        self.matric_number = matric_number
        self.department = department
        self.level = level
        self.cgpa = float(cgpa)

    def calculate_class(self):
        """Classifies the student based on their CGPA."""
        if 4.50 <= self.cgpa <= 5.00:
            return "First Class"
        elif 3.50 <= self.cgpa < 4.50:
            return "Second Class Upper"
        elif 2.40 <= self.cgpa < 3.50:
            return "Second Class Lower"
        elif 1.50 <= self.cgpa < 2.40:
            return "Third Class"
        else:
            return "Pass"

    def display_information(self):
        """Displays the student's full profile and classification in a clean format."""
        print("-" * 45)
        print(f"Name:         {self.name.title()}")
        print(f"Matric No:    {self.matric_number}")
        print(f"Department:   {self.department}")
        print(f"Level:        {self.level}")
        print(f"CGPA:         {self.cgpa:.2f}")
        print(f"Class:        {self.calculate_class()}")


print("=== QUESTION 7: Cohort CGPA Classification ===")

# Creating five unique student objects
student1 = Student("Adeoye Beulah Iremide", "DSA-2026-1013", "Data Science and Analytics", "200L", 4.85)
student2 = Student("Niggo", "CSC-2026-0045", "Computer Science", "300L", 3.90)
student3 = Student("Olamide Babatunde", "SENG-2026-0102", "Software Engineering", "400L", 2.80)
student4 = Student("Folashade Adeleke", "CYB-2026-0011", "Cybersecurity", "100L", 1.45)
student5 = Student("Ayodele Oluwaseun", "DSA-2026-0088", "Data Science and Analytics", "200L", 4.20)

# Storing them in a list and looping through to display their information
cohort = [student1, student2, student3, student4, student5]

for student in cohort:
    student.display_information()

print("-" * 45) # Final border for a clean look