import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load student dataset
data = pd.read_csv("students.csv")

print("\nSTUDENT PERFORMANCE DATA")
print("------------------------")

print(data)

# Calculate average marks
data["Average"] = data[["Maths", "Science", "English"]].mean(axis=1)

print("\nSTUDENT AVERAGE MARKS")
print("---------------------")
print(data[["Name", "Average"]])

# Calculate class average
class_average = np.mean(data["Average"])

print("\nClass Average:", round(class_average, 2))
# Assign grades

def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


data["Grade"] = data["Average"].apply(calculate_grade)

print("\nSTUDENT GRADES")
print("---------------------")
print(data[["Name", "Average", "Grade"]])
# Check missing values

print("\nMISSING VALUES ANALYSIS")
print("-----------------------")

print(data.isnull().sum())

total_missing = data.isnull().sum().sum()

print("\nTotal Missing Values:", total_missing)
# Student Performance Bar Chart

plt.figure(figsize=(10, 5))

plt.bar(data["Name"], data["Average"])

plt.xlabel("Student Name")
plt.ylabel("Average Marks")
plt.title("Student Performance Analysis")

plt.ylim(0, 100)
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("student_performance.png")

plt.show()
# Subject-wise Performance Chart

subjects = ["Maths", "Science", "English"]

subject_averages = data[subjects].mean()

plt.figure(figsize=(8, 5))

plt.bar(subjects, subject_averages)

plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.title("Subject-wise Class Performance")

plt.ylim(0, 100)
plt.tight_layout()

plt.savefig("subject_performance.png")

plt.show()