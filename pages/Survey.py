# This creates the page for users to input data.
# The collected data should be appended to the 'data.csv' file.

import streamlit as st
import pandas as pd
import os  # The 'os' module is used for file system operations (e.g. checking if a file exists)

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Survey",
    page_icon="📝",
)

# PAGE TITLE AND USER DIRECTIONS
st.title("Study Hours Survey")
st.write("Fill out the form below to track how you manage your academic time each day")

# DATA INPUT FORM
# 'st.form' creates a container that groups input widgets.
# The form is submitted only when the user clicks the 'st.form_submit_button'.
# This is useful for preventing the app from re-running every time a widget is changed.
with st.form("survey_form"):

    name_input = st.text_input("Your name:")

    year_input = st.selectbox(
        "What year are you in school?",
        options=["Select your year", "Freshman", "Sophomore", "Junior", "Senior", "Graduate"])


    mon = st.number_input("Monday hours of class or homework", min_value=0.0, max_value=24.0, step=0.25)
    tue = st.number_input("Tuesday hours of class or homework", min_value=0.0, max_value=24.0, step=0.25)
    wed = st.number_input("Wednesday hours of class or homework", min_value=0.0, max_value=24.0, step=0.25)
    thu = st.number_input("Thursday hours of class or homework", min_value=0.0, max_value=24.0, step=0.25)
    fri = st.number_input("Friday hours of class or homework", min_value=0.0, max_value=24.0, step=0.25)
    sat = st.number_input("Saturday hours of class or homework", min_value=0.0, max_value=24.0, step=0.25)
    sun = st.number_input("Sunday hours of class or homework", min_value=0.0, max_value=24.0, step=0.25)

    # The submit button for the form
    submitted = st.form_submit_button("Submit Data")

    # This block of code runs ONLY when the submit button is clicked.
    if submitted:
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        hours = [mon, tue, wed, thu, fri, sat, sun]

        csv_path = "data.csv"
        file_exists_and_nonempty = (
            os.path.exists(csv_path) and os.path.getsize(csv_path) > 0)

        new_rows = pd.DataFrame({
            "Category": days,
            "Value":    [str(h) for h in hours]})

        new_rows.to_csv(
            csv_path,
            mode="a",
            header=not file_exists_and_nonempty,
            index=False)

        st.success("Your data has been saved!")
        st.write(f"Weekly average: **{sum(hours)/7:.2f} hours/day**")

# DATA DISPLAY
# This section shows the current contents of the CSV file, which helps in debugging.
st.divider() # Adds a horizontal line for visual separation.
st.header("Current Data in CSV")

# Check if the CSV file exists and is not empty before trying to read it.
if os.path.exists('data.csv') and os.path.getsize('data.csv') > 0:
    try:
        # Read the CSV file into a pandas DataFrame.
        current_data_df = pd.read_csv('data.csv')
        # Display the DataFrame as a table.
        st.dataframe(current_data_df)
        st.write(f"**Total responses: {len(current_data_df)}**")
    except Exception as e:
        st.warning("The 'data.csv' file exists but has no data yet.")
else:
    st.warning("The 'data.csv' file is empty or does not exist yet.")
