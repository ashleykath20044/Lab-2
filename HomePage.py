# This creates the main landing page for the Streamlit application.
# Contains an introduction to the project and guide users to other pages.

# Import Streamlit
import streamlit as st

# st.set_page_config() is used to configure the page's appearance in the browser tab.
# It's good practice to set this as the first Streamlit command in your script.
st.set_page_config(
    page_title="Home Page",  # The title that appears in the browser tab
    page_icon="🏠",         # An emoji that appears as the icon in the browser tab
)

# WELCOME PAGE TITLE
st.title("Welcome to Web Dev Lab 2")
st.subheader("Study Hours Tracker")


# INTRODUCTORY TEXT
st.write("""
- CS 1301
- Section B""")

st.divider()

### Pages:
st.subheader("You can navigate to the different pages using the sidebar on the left")
st.write("""
- **Survey**: Input the amount of hours you spend in class or doing homework each day of the week.
- **Visuals**: Go here to see the study data visualized in different graphs.
""")

# OPTIONAL: ADD AN IMAGE
# 1. Navigate to the 'images' folder in your Lab02 directory.
# 2. Place your image file (e.g., 'welcome_image.png') inside that folder.
# 3. Uncomment the line below and change the filename to match yours.
#
# st.image("images/welcome_image.png")
