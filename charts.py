import matplotlib.pyplot as plt

# Sample data
months = ["Jan", "Feb", "Mar", "Apr"]
sales = [120, 150, 100, 180]

students = ["Python", "Java", "C++", "SQL"]
student_count = [40, 25, 20, 15]

hours = [2, 4, 6, 8, 10]
marks = [45, 55, 65, 75, 90]

# Create one figure with four charts
fig, axes = plt.subplots(2, 2, figsize=(10, 8))

# Chart 1: Bar Chart
axes[0, 0].bar(months, sales)
axes[0, 0].set_title("Monthly Sales")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Sales")

# Chart 2: Line Chart
axes[0, 1].plot(months, sales, marker="o")
axes[0, 1].set_title("Sales Trend")
axes[0, 1].set_xlabel("Month")
axes[0, 1].set_ylabel("Sales")

# Chart 3: Pie Chart
axes[1, 0].pie(
    student_count,
    labels=students,
    autopct="%1.1f%%"
)
axes[1, 0].set_title("Student Course Percentage")

# Chart 4: Scatter Plot
axes[1, 1].scatter(hours, marks)
axes[1, 1].set_title("Study Hours vs Marks")
axes[1, 1].set_xlabel("Study Hours")
axes[1, 1].set_ylabel("Marks")

# Adjust layout
plt.tight_layout()

# Save the chart
plt.savefig("chart_dashboard.png")

# Display the chart
plt.show() 