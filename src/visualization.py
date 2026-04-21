import matplotlib.pyplot as plt
import os

os.makedirs("outputs/plots", exist_ok=True)

def region_plot(df):
    plt.figure()
    df.groupby("Region")["Sales"].sum().plot(kind="bar")
    plt.title("Sales by Region")
    plt.savefig("outputs/plots/region.png", dpi=300)
    plt.show()

def category_plot(df):
    plt.figure()
    df.groupby("Category")["Sales"].sum().plot(kind="bar")
    plt.title("Sales by Category")
    plt.savefig("outputs/plots/category.png", dpi=300)
    plt.show()

def monthly_plot(df):
    plt.figure()
    df.groupby("Month")["Sales"].sum().plot()
    plt.title("Monthly Sales Trend")
    plt.savefig("outputs/plots/monthly.png", dpi=300)
    plt.show()

def sales_distribution(df):
    plt.figure()
    plt.hist(df["Sales"], bins=20)
    plt.title("Sales Distribution")
    plt.savefig("outputs/plots/distribution.png", dpi=300)
    plt.show()