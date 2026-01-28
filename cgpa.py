import streamlit as st
st.title("Simple CGPA Calculator")
GRADE_POINTS = {"A": 4.0,"B": 3.0,"C": 2.0,"D": 1.0,"F": 0.0,}
num_courses = st.number_input("Enter the number of courses:", min_value=1, value=1)
credits = []
grades = []
for i in range(num_courses):
    st.subheader(f"Course {i+1}")
    credit = st.number_input(f"Credits for Course {i+1}:", min_value=1, value=3)
    grade = st.selectbox(f"Grade for Course {i+1}:", list(GRADE_POINTS.keys()))
    credits.append(credit)
    grades.append(grade)
if st.button("Calculate CGPA"):
    total_credits = sum(credits)
    total_grade_points = 0
    for i in range(num_courses):
        total_grade_points += credits[i] * GRADE_POINTS[grades[i]]
    if total_credits > 0:
        cgpa = total_grade_points / total_credits
        st.success(f"Your calculated CGPA is: **{cgpa:.2f}**")
    else:
        st.warning("Total credits cannot be zero. Please enter valid inputs.")

