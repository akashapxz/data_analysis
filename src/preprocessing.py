import pandas as pd
import numpy as np

def clean_data(df):
    # Remove duplicates
    df.drop_duplicates(inplace=True)

    # Fix column names
    df.columns = df.columns.str.strip()

    # Convert dates (IMPORTANT FIX)
    df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True, errors="coerce")
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], dayfirst=True, errors="coerce")

    # Drop invalid dates
    df.dropna(subset=["Order Date"], inplace=True)

    # Convert numeric safely
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")

    # Fill missing values
    df.ffill(inplace=True)

    return df


def feature_engineering(df):
    df["Year"] = df["Order Date"].dt.year
    df["Month"] = df["Order Date"].dt.month

    return df