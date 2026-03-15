📌 Project Overview

This project analyzes crowd data from events and provides an interactive dashboard to explore trends, severity levels, and city-wise crowd patterns.

Users can filter the data by date, city, and event type to gain meaningful insights.

The goal is to:

Understand crowd dynamics

Identify high-risk events

Support data-driven decisions for safety management

🚀 Features
📂 Data Interaction

Upload a cleaned CSV and view data dynamically

📊 Interactive Visualizations (Using Plotly)

Crowd size trends over time

Average crowd size by city

Event type distribution

Severity analysis

🎛 Filters

City

Date

Event Type

📈 Key Metrics Displayed

Total records

Maximum crowd size

Average crowd size

Number of high-severity events

✔ Fully interactive and responsive to user input

🛠 Technologies Used

Python – Data analysis and scripting

Pandas – Data cleaning, filtering, aggregation

Plotly – Interactive and dynamic charts

Streamlit – Web dashboard development

📊 Data Description

The dataset used is a simulated dataset of crowd events with the following columns:

Date – Date of the event

City – City where the event occurred

Event – Type of event (Concert, Sports Event, Religious Festival)

People_Count – Estimated number of attendees

Severity – Low, Medium, High (based on crowd size)

The CSV can be updated or replaced with real datasets in the future.

▶ How to Run

Clone or download the repository

Ensure Python is installed

Install required packages:

pip install streamlit pandas plotly

Run the dashboard:

streamlit run dashboard.py

Upload cleaned_data.csv in the dashboard interface

🔎 Insights & Observations

Some cities consistently have higher crowd counts in certain event types

High-severity events tend to occur during religious festivals

Time-based trends help identify peak crowd periods

Filters allow detailed city-event level analysis

🔮 Future Work

Integrate real-time data sources for live dashboards

Add alert notifications for high-severity events

Implement predictive analytics using machine learning

Enhance visualizations with additional chart types (heatmaps, line trends, scatter plots)

🖼 Screenshot / Preview

(Add a screenshot or GIF of your dashboard here)

📝 Notes

Dashboard is fully interactive and ready for exploration

Dataset is for practice purposes and can be scaled

Suitable for data visualization learning, presentations, and hackathon projects