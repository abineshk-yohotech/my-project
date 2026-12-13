# Day 3 (first half) - Task 2 : Pandas DataFrame basics
# name : <Abinesh k>

import numpy as np
import pandas as pd

# first I create the csv file myself, then read it back like a real dataset
staff_csv = """id,name,department,salary,city
1,Arun,Sales,30000,Chennai
2,Priya,HR,45000,Chennai
3,Rahul,IT,60000,Bangalore
4,Divya,IT,75000,Chennai
5,Karthik,Finance,90000,Mumbai
6,Meena,Sales,52000,Bangalore
7,Suresh,IT,68000,Chennai
8,Anitha,HR,48000,Mumbai
"""
with open("employees.csv", "w") as fh:
    fh.write(staff_csv)

df = pd.read_csv("employees.csv")

# ---- first look at the data ----
print("--- head() ---")
print(df.head())
print("\n--- info() ---")
df.info()                       # info() prints by itself, no print() needed
print("\n--- describe() ---")
print(df.describe())

print("\nWhat these three show:")
print("1. head()     -> the first 5 rows, a quick look at how the data looks")
print("2. info()     -> column names, data types and how many values are not empty")
print("3. describe() -> count, mean, min, max and quartiles of the number columns")

# ---- selecting columns ----
print("\nOne column (name):")
print(df["name"])
print("\nTwo columns (name + salary), note the double brackets:")
print(df[["name", "salary"]])

# ---- loc (by label / condition) and iloc (by position) ----
chennai_people = df.loc[df["city"] == "Chennai", "name"].tolist()
print("\nChennai:", ", ".join(chennai_people))

print("\niloc[0:3, 1:3] -> rows 0 to 2, columns 1 to 2 (end is not included):")
print(df.iloc[0:3, 1:3])

# ---- filtering ----
rich = df[df["salary"] > 50000]
print(f"\nSalary above 50000: {len(rich)} employees")

it_team = df[df["department"] == "IT"]
print("IT department:", ", ".join(it_team["name"]))
print("IT head count:", len(it_team))

# ---- Bonus: 24 numbers -> 2 x 3 x 4 ----
cube = np.arange(24).reshape(2, 3, 4)
print("\nBonus - full shape:", cube.shape)
for i in range(cube.shape[0]):          # axis 0 has 2 slices
    print(f"slice {i} shape:", cube[i].shape)