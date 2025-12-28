import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set Page Configuration
st.set_page_config(page_title="CORD-19 Analysis", layout="wide")

# --- Title and Description ---
st.title("🦠 CORD-19 Research Metadata Analysis")
st.markdown("""
This app explores research papers related to COVID-19, SARS-CoV-2, and other coronaviruses.
""")

# --- Data Loading ---
@st.cache_data # This prevents reloading the data every time you click a button
def load_data():
    # Load only a sample (10,000 rows) to keep the app fast
    # Ensure metadata.csv is in the same folder
    try:
        df = pd.read_csv('metadata.csv', low_memory=False, nrows=10000)
        # Convert publish_time to datetime
        df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
        return df
    except FileNotFoundError:
        return None

df = load_data()

if df is not None:
    # --- Sidebar Filters ---
    st.sidebar.header("Filters")
    source_filter = st.sidebar.multiselect(
        "Select Source", options=df['source_x'].unique(), default=df['source_x'].unique()
    )
    
    filtered_df = df[df['source_x'].isin(source_filter)]

    # --- Task 1: Data Exploration ---
    st.header("1. Dataset Overview")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Papers (Sample)", len(df))
    col2.metric("Filtered Papers", len(filtered_df))
    col3.metric("Missing Titles", df['title'].isnull().sum())

    st.write("First 5 rows of the dataset:")
    st.dataframe(filtered_df.head())

    # --- Task 2: Analysis (Journal Counts) ---
    st.header("2. Top Journals")
    top_journals = filtered_df['journal'].value_counts().head(10)
    
    fig, ax = plt.subplots()
    sns.barplot(x=top_journals.values, y=top_journals.index, palette="mako", ax=ax)
    ax.set_xlabel("Number of Papers")
    st.pyplot(fig)

    # --- Task 3: Visualization (Publication Trends) ---
    st.header("3. Publication Trends Over Time")
    # Group by year
    year_counts = filtered_df['publish_time'].dt.year.value_counts().sort_index()
    
    st.line_chart(year_counts)

else:
    st.error("Please ensure 'metadata.csv' is in the project directory.")
