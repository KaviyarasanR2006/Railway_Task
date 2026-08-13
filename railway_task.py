import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Load Dataset
df = pd.read_csv("Railway_info.csv")

# Clean days column
df["days"] = df["days"].astype(str).str.strip().str.title()

print("First 10 Rows")
print(df.head(10))

print("\nDataset Info")
df.info()

print("\nMissing Values")
print(df.isnull().sum())

#Basic Statistics
print("\nTotal Trains:", len(df))
print("Unique Source Stations:", df["Source_Station_Name"].nunique())
print("Unique Destination Stations:", df["Destination_Station_Name"].nunique())

print("\nMost Common Source Station")
print(df["Source_Station_Name"].value_counts().head(1))

print("\nMost Common Destination Station")
print(df["Destination_Station_Name"].value_counts().head(1))

#Data Cleaning
df["Source_Station_Name"] = df["Source_Station_Name"].str.upper()
df["Destination_Station_Name"] = df["Destination_Station_Name"].str.upper()

print("\nData Cleaning Completed!")

# Data Filtering
saturday_trains = df[df["days"] == "Saturday"]

print("\nSaturday Trains")
print(saturday_trains.head(10))

station_name = "CST-MUMBAI"

source_trains = df[df["Source_Station_Name"] == station_name]

print(f"\nTrains Starting From {station_name}")
print(source_trains.head(10))

# Grouping
source_count = df.groupby("Source_Station_Name").size()

print("\nTrains From Each Source Station")
print(source_count)

avg_trains = df.groupby("Source_Station_Name")["Train_No"].count() / 7

print("\nAverage Trains Per Day")
print(avg_trains)

#  Data Enrichment
weekday = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

df["Category"] = df["days"].apply(
    lambda x: "Weekday" if x in weekday else "Weekend"
)

print("\nCategory Column Added")
print(df[["Train_Name", "days", "Category"]].head())

# Pattern Analysis
print("\nUnique Days")
print(df["days"].unique())

day_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

day_count = df["days"].value_counts().reindex(day_order, fill_value=0)

print("\nTrain Distribution")
print(day_count)

# Bar Chart
plt.figure(figsize=(8,5))
plt.bar(day_count.index, day_count.values)

plt.title("Train Distribution by Day")
plt.xlabel("Days")
plt.ylabel("Number of Trains")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Line Chart
plt.figure(figsize=(8,5))
plt.plot(day_count.index, day_count.values, marker="o")

plt.title("Train Distribution by Day (Line Chart)")
plt.xlabel("Days")
plt.ylabel("Number of Trains")
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Heatmap

plt.figure(figsize=(5,4))

heatmap_data = pd.DataFrame(day_count)

sns.heatmap(
    heatmap_data,
    annot=True,
    cmap="Blues",
    fmt="d"
)

plt.title("Train Distribution Heatmap")
plt.tight_layout()
plt.show()

# Final Report

print("\n========== FINAL REPORT ==========")
print("Dataset Loaded Successfully")
print("Missing Values Checked")
print("Station Names Standardized")
print("Saturday Trains Filtered")
print("Source Station Analysis Completed")
print("Average Trains Per Day Calculated")
print("Weekday & Weekend Categories Created")
print("Bar Chart Generated")
print("Line Chart Generated")
print("Heatmap Generated")
print("Task Completed Successfully")