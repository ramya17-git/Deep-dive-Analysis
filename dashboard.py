import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.title("📊 Deep-Dive Analysis & Interactive Dashboard")
st.write("Explore your data dynamically and uncover key insights.")

uploaded_file = st.file_uploader("Upload your cleaned CSV", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.success("Data loaded successfully!")
    
    if st.checkbox("Show Raw Data"):
        st.dataframe(df.head(20))
 
    st.sidebar.header("Filter Data")

    if 'City' in df.columns:
        cities = df['City'].unique()
        selected_city = st.sidebar.multiselect("Select City", cities, default=cities)
        df = df[df['City'].isin(selected_city)]

    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'])
        start_date = st.sidebar.date_input("Start Date", df['Date'].min())
        end_date = st.sidebar.date_input("End Date", df['Date'].max())
        df = df[(df['Date'] >= pd.to_datetime(start_date)) & (df['Date'] <= pd.to_datetime(end_date))]

    st.subheader("Key Metrics")
    st.metric("Total Records", len(df))
    if 'People_Count' in df.columns:
        st.metric("Max Crowd Size", df['People_Count'].max())
        st.metric("Average Crowd Size", round(df['People_Count'].mean(),2))
 
    st.subheader("Visualizations")

    if 'Date' in df.columns and 'People_Count' in df.columns:
        fig1 = px.line(df, x='Date', y='People_Count', title="Crowd Size Trend Over Time")
        st.plotly_chart(fig1)

    if 'City' in df.columns:
        fig2 = px.bar(df.groupby('City')['People_Count'].mean().reset_index(),
                      x='City', y='People_Count',
                      title="Average Crowd Size by City")
        st.plotly_chart(fig2)
        
    if df.select_dtypes(include=np.number).shape[1] > 1:
        corr = df.select_dtypes(include=np.number).corr()
        fig3 = px.imshow(corr, text_auto=True, title="Correlation Heatmap")
        st.plotly_chart(fig3)

else:
    st.info("Please upload a cleaned CSV file to start dashboarding.")