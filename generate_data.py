import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

cities = ["Mumbai","Delhi","Kolkata","Chennai","Bangalore"]
events = ["Concert","Religious Festival","Sports Event"]
severity_levels = ["Low","Medium","High"]

num_rows = 500  

start_date = datetime(2026,1,1)

data = []

for i in range(num_rows):
    date = start_date + timedelta(days=i)
    city = random.choice(cities)
    event = random.choice(events)
    people_count = random.randint(300, 3500)
    
    if people_count < 600:
        severity = "Low"
    elif people_count < 1500:
        severity = "Medium"
    else:
        severity = "High"
    
    data.append([date.strftime("%Y-%m-%d"), city, event, people_count, severity])

df = pd.DataFrame(data, columns=["Date","City","Event","People_Count","Severity"])

df.to_csv("cleaned_data.csv", index=False)
print("✅ cleaned_data.csv created with", num_rows, "rows!")