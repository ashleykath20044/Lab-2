# This creates the page for displaying data visualizations.
# It should read data from both 'data.csv' and 'data.json' to create graphs.

import streamlit as st
import pandas as pd
import json # The 'json' module is needed to work with JSON files.
import os   # The 'os' module helps with file system operations.

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Visualizations",
    page_icon="📈",
)

# PAGE TITLE AND INFORMATION
st.title("Data Visualizations 📈")
st.write("This page displays graphs based on the collected data.")


# DATA LOADING
# A crucial step is to load the data from the files.
# It's important to add error handling to prevent the app from crashing if a file is empty or missing.

st.divider()
st.header("Load Data")

# TO DO:
# 1. Load the data from 'data.csv' into a pandas DataFrame.
#    - Use a 'try-except' block or 'os.path.exists' to handle cases where the file doesn't exist.
# 2. Load the data from 'data.json' into a Python dictionary.
#    - Use a 'try-except' block here as well.

csv_df = None
if os.path.exists("data.csv") and os.path.getsize("data.csv") > 0:
    try:
        csv_df = pd.read_csv("data.csv")
        csv_df["Value"] = pd.to_numeric(csv_df["Value"], errors="coerce")
        st.success("CSV data loaded successfully.")
    except Exception as e:
        st.error(f"Error loading CSV: {e}")
else:
    st.warning("data.csv is empty or does not exist. Submit the survey first.")


json_data = None
if os.path.exists("data.json") and os.path.getsize("data.json") > 0:
    try:
        with open("data.json", "r") as f:
            json_data = json.load(f)
        st.success("JSON data loaded successfully.")
    except Exception as e:
        st.error(f"Error loading JSON: {e}")
else:
    st.warning("data.json is empty or does not exist.")


if "selected_days" not in st.session_state:
    st.session_state.selected_days = ["Monday", "Tuesday", "Wednesday",
                                       "Thursday", "Friday", "Saturday", "Sunday"]

if "min_hours" not in st.session_state:
    st.session_state.min_hours = 0.0

if "chart_type" not in st.session_state:
    st.session_state.chart_type = "Bar Chart"

if "highlight_above" not in st.session_state:
    st.session_state.highlight_above = 5.0


# GRAPH CREATION
# The lab requires you to create 3 graphs: one static and two dynamic.
# You must use both the CSV and JSON data sources at least once.

st.divider()
st.header("Graphs")

# GRAPH 1: STATIC GRAPH
st.subheader("Graph 1: Average Study Hours by Student Year (Static)") # CHANGE THIS TO THE TITLE OF YOUR GRAPH
# TO DO:
# - Create a static graph (e.g., bar chart, line chart) using st.bar_chart() or st.line_chart().
# - Use data from either the CSV or JSON file.
# - Write a description explaining what the graph shows.
st.write("""This bar chart displays the average number of hours students study per day,
broken down by academic year (Freshman through Graduate). The data is loaded
from the JSON file and will not change based on any user input on this page.""")

if json_data is not None:
    labels = [dp["label"] for dp in json_data["data_points"]]
    values = [dp["value"] for dp in json_data["data_points"]]

    json_df = pd.DataFrame({"Student Year": labels, "Avg Daily Hours": values})
    json_df = json_df.set_index("Student Year")

    st.bar_chart(json_df)
    st.caption(f"Source: {json_data['chart_title']}")
else:
    st.warning("JSON data unavailable — cannot render Graph 1.")



# GRAPH 2: DYNAMIC GRAPH
st.divider()
st.subheader("Graph 2: Your Weekly Study Hours by Day (Dynamic)") # CHANGE THIS TO THE TITLE OF YOUR GRAPH
# TODO:
# - Create a dynamic graph that changes based on user input.
# - Use at least one interactive widget (e.g., st.slider, st.selectbox, st.multiselect).
# - Use Streamlit's Session State (st.session_state) to manage the interaction.
# - Add a '#NEW' comment next to at least 3 new Streamlit functions you use in this lab.
# - Write a description explaining the graph and how to interact with it.
st.write("""This line chart visualizes the study hours you submitted in the survey, plotted across
each day of the week. You can interact with it in two ways: Use the multiselect dropdown to choose which days of the week appear on the chart 
or use the slider to hide any days where your average falls below a certain threshold.
The mean and median cards below the chart update automatically as you adjust the filters.
""")

if csv_df is not None:
    all_days = ["Monday", "Tuesday", "Wednesday", "Thursday",
                "Friday", "Saturday", "Sunday"]


    selected = st.multiselect(  #NEW
        "Select days to display:",
        options=all_days,
        default=st.session_state.selected_days,
        key="day_multiselect"
    )
    st.session_state.selected_days = selected


    min_h = st.slider(  #NEW
        "Minimum hours to display:",
        min_value=0.0,
        max_value=24.0,
        value=st.session_state.min_hours,
        step=0.25,
        key="min_hours_slider")
    st.session_state.min_hours = min_h


    filtered = csv_df[
        csv_df["Category"].isin(st.session_state.selected_days) &
        (csv_df["Value"] >= st.session_state.min_hours)]


    agg = filtered.groupby("Category")["Value"].mean().reindex(
        [d for d in all_days if d in st.session_state.selected_days]).dropna()

    if not agg.empty:
        plot_df = agg.rename("Avg Hours").to_frame()
        st.line_chart(plot_df)  #NEW

        # extra credit
        mean_val = agg.mean()
        median_val = agg.median()

        prev_mean = st.session_state.get("prev_mean_g2", mean_val)
        prev_median = st.session_state.get("prev_median_g2", median_val)

        col1, col2 = st.columns(2)
        with col1:
            st.metric(  #NEW
                label="Mean Study Hours",
                value=f"{mean_val:.2f} hrs",
                delta=f"{mean_val - prev_mean:.2f} from last view"
            )
        with col2:
            st.metric(
                label="Median Study Hours",
                value=f"{median_val:.2f} hrs",
                delta=f"{median_val - prev_median:.2f} from last view"
            )

        st.session_state.prev_mean_g2 = mean_val
        st.session_state.prev_median_g2 = median_val
    else:
        st.info("No data matches the current filters. Try lowering the minimum hours or selecting more days.")
else:
    st.warning("CSV data unavailable — cannot render Graph 2.")


# GRAPH 3: DYNAMIC GRAPH
st.divider()
st.subheader("Graph 3: Study Hours by Student Year — Highlight Threshold (Dynamic)") # CHANGE THIS TO THE TITLE OF YOUR GRAPH
# TO DO:
# - Create another dynamic graph.
# - If you used CSV data for Graph 1 & 2, you MUST use JSON data here (or vice-versa).
# - This graph must also be interactive and use Session State.
# - Remember to add a description and use '#NEW' comments.
st.write("""
This chart uses the same JSON dataset as Graph 1, but lets you explore it interactively.
You can interact with it in two ways: Use the radio buttons to toggle between a Bar Chart and an Area Chart view or
drag the slider to set an hours-per-day threshold. The app will list
  which student years fall above or below that cutoff, helping you identify which groups
  study the most relative to your benchmark.
The mean and median cards below update to reflect the full JSON dataset.
""")

if json_data is not None:
    chart_type = st.radio(  #NEW
        "Select chart type:",
        options=["Bar Chart", "Area Chart"],
        index=["Bar Chart", "Area Chart"].index(st.session_state.chart_type),
        horizontal=True,
        key="chart_type_radio"
    )
    st.session_state.chart_type = chart_type
 
    threshold = st.slider(
        "Highlight groups averaging above (hours):",
        min_value=0.0,
        max_value=12.0,
        value=st.session_state.highlight_above,
        step=0.1,
        key="highlight_slider"
    )
    st.session_state.highlight_above = threshold
 
    year_values = {dp["label"]: dp["value"] for dp in json_data["data_points"]}
    json_plot_df = pd.DataFrame({
        "Student Year": list(year_values.keys()),
        "Avg Daily Hours": list(year_values.values())
    }).set_index("Student Year")
 
    if st.session_state.chart_type == "Bar Chart":
        st.bar_chart(json_plot_df)
    else:
        st.area_chart(json_plot_df)
 
    above = [yr for yr, val in year_values.items() if val > threshold]
    below = [yr for yr, val in year_values.items() if val <= threshold]
    st.write(f"**Above {threshold:.1f} hrs/day:** {', '.join(above) if above else 'None'}")
    st.write(f"**At or below {threshold:.1f} hrs/day:** {', '.join(below) if below else 'None'}")
 
    # extra credit
    json_series = pd.Series(list(year_values.values()))
    mean_j = json_series.mean()
    median_j = json_series.median()
    prev_mean_j = st.session_state.get("prev_mean_g3", mean_j)
    prev_median_j = st.session_state.get("prev_median_g3", median_j)
 
    col3, col4 = st.columns(2)
    with col3:
        st.metric(
            label="Mean (all years)",
            value=f"{mean_j:.2f} hrs",
            delta=f"{mean_j - prev_mean_j:.2f} from last view"
        )
    with col4:
        st.metric(
            label="Median (all years)",
            value=f"{median_j:.2f} hrs",
            delta=f"{median_j - prev_median_j:.2f} from last view"
        )
 
    st.session_state.prev_mean_g3 = mean_j
    st.session_state.prev_median_g3 = median_j
 
else:
    st.warning("JSON data unavailable — cannot render Graph 3.")
