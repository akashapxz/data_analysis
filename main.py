from src.data_loader import load_data
from src.preprocessing import clean_data, feature_engineering
from src.analysis import *
from src.visualization import *

import os

df = load_data()

df = clean_data(df)
df = feature_engineering(df)

# Save processed data
os.makedirs("outputs", exist_ok=True)
df.to_csv("outputs/processed_data.csv", index=False)

# Analysis
basic_info(df)
sales_by_region(df)
category_analysis(df)
monthly_trend(df)
numpy_analysis(df)

# Visualization
region_plot(df)
category_plot(df)
monthly_plot(df)
sales_distribution(df)