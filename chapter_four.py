import streamlit as st
import pandas as pd

st.title("Database Viewer")

file = st.file_uploader("Upload a CSV file", type=["csv"])

st.sidebar.title("Options")
show_preview = st.sidebar.checkbox("Show Data Preview", value=True)
show_summary = st.sidebar.checkbox("Show Statistical Summary", value=True)
show_dtypes = st.sidebar.checkbox("Show Column Data Types", value=True)
show_missing = st.sidebar.checkbox("Show Missing Values", value=True)
show_value_counts = st.sidebar.checkbox("Show Value Counts for Each Column", value=True)
show_correlation = st.sidebar.checkbox("Show Correlation Matrix", value=True)

if file:
    df = pd.read_csv(file)
    
    if show_preview:
        st.write("Data Preview:")
        st.dataframe(df)

    if show_summary:
        st.write("Statistical Summary:")
        st.write(df.describe())

    if show_dtypes:
        st.write("Column Data Types:")
        dtypes = pd.DataFrame(df.dtypes, columns=["Data Type"])
        st.dataframe(dtypes)

    if show_missing:
        st.write("Missing Values:")
        missing_values = pd.DataFrame(df.isnull().sum(), columns=["Missing Values"])
        st.dataframe(missing_values)

    if show_value_counts:
        st.write("Value Counts for Each Column:")
        for column in df.columns:
            st.write(f"Value counts for column: {column}")
            st.dataframe(df[column].value_counts())

    if show_correlation:
        st.write("Correlation Matrix:")
        numeric_df = df.select_dtypes(include=['number'])
        if not numeric_df.empty:
            st.dataframe(numeric_df.corr())
        else:
            st.write("No numeric columns available for correlation matrix.")

if file:
    cities = df['City'].unique() if 'City' in df.columns else []
    selected_city = st.selectbox("Select a city to filter data:", options=cities)
    df_filtered = df[df['City'] == selected_city] if 'City' in df.columns else df
    st.write(f"Data for city: {selected_city}")
    st.dataframe(df_filtered)

# if file:
#     cities = df['City'].unique()
#     selected_city = st.selectbox("Select a city to filter data:", options=cities)
#     df_filtered = df[df['City'] == selected_city]
#     st.write(f"Data for city: {selected_city}")
#     st.dataframe(df_filtered)

if st.button("Clear Data"):
    st.cache_data.clear()
    st.rerun()