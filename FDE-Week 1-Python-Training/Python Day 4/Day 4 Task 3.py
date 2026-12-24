#!/usr/bin/env python
# coding: utf-8

# In[2]:


# Week 1 - Day 4 | First half, Task 1
# Visualising the employee records and the given monthly sales values.
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path.cwd()
csv_file = folder / "employees.csv"
if not csv_file.exists():
    csv_file = folder / "project" / "data" / "employees.csv"

employees = pd.read_csv(csv_file)
reports = folder / "project" / "reports"
reports.mkdir(parents=True, exist_ok=True)

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

department_colors = {
    "Finance": "#287D8E",
    "HR": "#D17C53",
    "IT": "#5369A8",
    "Sales": "#57926E"
}

# Each chart has its own function so I can reuse it in the bonus dashboard.
def salary_by_department(ax):
    averages = employees.groupby("department")["salary"].mean()
    colors = [department_colors.get(dept, "#888888") for dept in averages.index]
    bars = ax.bar(averages.index, averages.values, color=colors)
    ax.bar_label(bars, labels=[f"{value:,.0f}" for value in averages], padding=3)
    ax.set_ylim(0, averages.max() * 1.18)
    ax.set(title="Average salary by department",
           xlabel="Department", ylabel="Average salary")


def salary_distribution(ax):
    ax.hist(employees["salary"], bins=5, color="#287D8E", edgecolor="white")
    ax.set(title="How employee salaries are spread",
           xlabel="Salary", ylabel="Number of employees")


def salary_by_id(ax):
    for department, group in employees.groupby("department"):
        ax.scatter(group["id"], group["salary"], s=70,
                   color=department_colors.get(department, "#888888"),
                   label=department)
    ax.set(title="Employee ID vs salary", xlabel="Employee ID", ylabel="Salary")
    ax.legend(title="Department", fontsize=8)


def monthly_sales(ax):
    ax.plot(months, sales, color="#5369A8", marker="o", linewidth=2)
    ax.set(title="Monthly sales trend (Jan-Jun)",
           xlabel="Month", ylabel="Sales")


def tidy_chart(ax):
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


charts = [
    (salary_by_department, "01_average_salary.png"),
    (salary_distribution, "02_salary_distribution.png"),
    (salary_by_id, "03_employee_salary_scatter.png"),
    (monthly_sales, "04_monthly_sales.png")
]

# Save a separate image for every required chart.
for draw_chart, filename in charts:
    figure, axis = plt.subplots(figsize=(7, 4.5))
    draw_chart(axis)
    tidy_chart(axis)
    figure.tight_layout()
    figure.savefig(reports / filename, dpi=160)
    plt.close(figure)
    print("Saved:", filename)

# Bonus: all four charts in a single 2 x 2 dashboard.
figure, axes = plt.subplots(2, 2, figsize=(12, 8))
for axis, (draw_chart, _) in zip(axes.flat, charts):
    draw_chart(axis)
    tidy_chart(axis)

figure.suptitle("Employee and sales overview", fontsize=16)
figure.tight_layout(rect=[0, 0, 1, 0.94])
figure.savefig(reports / "05_bonus_dashboard.png", dpi=160)
plt.close(figure)

print("Saved: 05_bonus_dashboard.png")
print("\nCharts are available in:", reports)

