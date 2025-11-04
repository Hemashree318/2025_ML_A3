import pandas as pd
df = pd.read_csv("StudentsPerformance.csv")

# Let's choose math score as splitting feature
threshold = 60

# Perform two-way split
group_A = df[df["math score"] >= threshold]   # Pass group
group_B = df[df["math score"] < threshold]    # Fail group

# Print results
print("=== Two-Way Split on math score >= 60 ===\n")
print("Group A (Pass):", len(group_A), "students")
print(group_A.head(), "\n")

print("Group B (Fail):", len(group_B), "students")
print(group_B.head())
