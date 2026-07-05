# ==========================================
# QUESTION 6: String Manipulation & Visualization
# ==========================================
import pandas as pd
import matplotlib.pyplot as plt

print("=== QUESTION 6A: Pandas String Functions ===")

# Creating a global, corporate-style dataset (Tech Bootcamp Candidates)
data = {
    'Candidate_Name': ['LI WEI', 'SOPHIA MULLER', 'ARTHUR PENDRAGON', 'CHLOE KIM', 'OMAR TARIQ'],
    'Email_Address': ['li.wei@techcorp.com', 'sophia@globaldata.de', 'arthur@fintech.uk', 'chloe@innovate.kr', 'omar@desert-tech.ae'],
    'Term1_Marks': [85, 78, 92, 88, 75],
    'Term2_Marks': [89, 85, 95, 90, 82],
    'Term3_Marks': [95, 88, 98, 94, 86],
    'Math_Score': [92, 85, 96, 89, 78],
    'Science_Score': [88, 82, 94, 91, 75]
}

# Convert dictionary to a Pandas DataFrame
df = pd.DataFrame(data)

# 1. Convert all names to lowercase using Pandas string functions
df['Lowercase_Name'] = df['Candidate_Name'].str.lower()

# 2. Extract domain names from email addresses
# split('@') splits the email into two parts: [name, domain]. .str[1] grabs the domain part.
df['Email_Domain'] = df['Email_Address'].str.split('@').str[1]

# Display the resulting DataFrame columns
print("\n--- Global Candidate Data ---")
print(df[['Candidate_Name', 'Lowercase_Name', 'Email_Address', 'Email_Domain']])


print("\n=== QUESTION 6B: Data Visualization ===")
print("NOTE: Close each graph window after it pops up to load the next one!")

# Set a clean, high-end style for the plots
plt.style.use('ggplot')

# --- Plot 1: Line plot of student marks over time ---
plt.figure(figsize=(10, 5))
terms = ['Phase 1', 'Phase 2', 'Phase 3']

# Loop through each candidate to plot their progress
for index, row in df.iterrows():
    marks = [row['Term1_Marks'], row['Term2_Marks'], row['Term3_Marks']]
    plt.plot(terms, marks, marker='o', linewidth=2, label=row['Candidate_Name'].title())

plt.title('Candidate Assessment Progression Over Time', fontsize=14, fontweight='bold')
plt.xlabel('Assessment Phase', fontsize=12)
plt.ylabel('Total Marks', fontsize=12)
plt.legend()
plt.tight_layout()
plt.show() # This pauses the script and opens the graph window!


# --- Plot 2: Histogram of marks distribution ---
plt.figure(figsize=(8, 5))
# We will use the Math Scores to show the distribution
plt.hist(df['Math_Score'], bins=5, color='teal', edgecolor='black', alpha=0.8)

plt.title('Distribution of Math Scores Across Cohort', fontsize=14, fontweight='bold')
plt.xlabel('Math Score Range', fontsize=12)
plt.ylabel('Number of Candidates (Frequency)', fontsize=12)
plt.tight_layout()
plt.show() 


# --- Plot 3: Scatter plot comparing math vs science scores ---
plt.figure(figsize=(8, 5))
plt.scatter(df['Math_Score'], df['Science_Score'], color='crimson', edgecolors='black', s=120)

# Adding the candidate names as labels to the dots for a professional touch
for i, txt in enumerate(df['Lowercase_Name']):
    plt.annotate(txt.title(), (df['Math_Score'][i], df['Science_Score'][i]), xytext=(5, 5), textcoords='offset points')

plt.title('Correlation: Math vs Science Scores', fontsize=14, fontweight='bold')
plt.xlabel('Math Score', fontsize=12)
plt.ylabel('Science Score', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()