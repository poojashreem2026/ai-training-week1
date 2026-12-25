import streamlit as st
from pathlib import Path

figures = Path(__file__).parent / "reports" / "figures"

st.set_page_config(
    page_title="Employee Data Analysis"
)

st.title("Employee Data Analysis Dashboard")

st.write("Week 1 - Day 5 Bonus Challenge")

st.header("1. Average Salary by Department")

st.image(str(figures / "bar_chart.png"))

st.write("Finance has the highest average salary.")

st.header("2. Employee Salary Distribution")

st.image(str(figures / "histogram.png"))

st.write("Employee salaries range from INR 30,000 to INR 90,000.")

st.success("Bonus Challenge Completed!")