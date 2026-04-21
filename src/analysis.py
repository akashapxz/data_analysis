import numpy as np

def basic_info(df):
    print("\n--- DATA INFO ---")
    print(df.info())

def sales_by_region(df):
    print("\n--- SALES BY REGION ---")
    print(df.groupby("Region")["Sales"].sum())

def category_analysis(df):
    print("\n--- CATEGORY SALES ---")
    print(df.groupby("Category")["Sales"].sum())

def monthly_trend(df):
    print("\n--- MONTHLY SALES ---")
    print(df.groupby("Month")["Sales"].sum())

def numpy_analysis(df):
    arr = df["Sales"].values
    print("\n--- NUMPY ANALYSIS ---")
    print("Mean:", np.mean(arr))
    print("Std:", np.std(arr))