import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
os.makedirs("images", exist_ok=True)
df = pd.read_csv("StudentsPerformance.csv")
print("FIRST 5 ROWS")
print(df.head())
print("\nDATASET INFO")
print(df.info())
plt.figure(figsize=(6,4))
sns.countplot(x='gender', data=df)
plt.title("Gender Distribution")
plt.savefig("images/gender_distribution.png")
plt.show()
plt.figure(figsize=(8,5))
sns.histplot(df['math score'], bins=30)
plt.title("Math Score Distribution")
plt.xlabel("Math Score")
plt.savefig("images/math_score_distribution.png")
plt.show()
plt.figure(figsize=(8,5))
sns.histplot(df['reading score'], bins=30)
plt.title("Reading Score Distribution")
plt.xlabel("Reading Score")
plt.savefig("images/reading_score_distribution.png")
plt.show()
plt.figure(figsize=(8,5))
sns.histplot(df['writing score'], bins=30)
plt.title("Writing Score Distribution")
plt.xlabel("Writing Score")
plt.savefig("images/writing_score_distribution.png")
plt.show()
plt.figure(figsize=(8,5))
sns.scatterplot(
    x='reading score',
    y='writing score',
    data=df
)
plt.title("Reading vs Writing Scores")
plt.savefig("images/reading_vs_writing.png")
plt.show()
plt.figure(figsize=(6,4))
sns.countplot(x='lunch', data=df)
plt.title("Lunch Type Distribution")
plt.savefig("images/lunch_distribution.png")
plt.show()
plt.figure(figsize=(6,4))
sns.countplot(
    x='test preparation course',
    data=df
)
plt.title("Test Preparation Course")
plt.savefig("images/test_preparation.png")
plt.show()
print("\nVisualization Completed Successfully")