#use for data  read, clean and process 
import pandas as pd

#use to draw charts
import matplotlib.pyplot as plt

# Step 1: Load dataset
df = pd.read_csv("fitness_data.csv")

# Convert Date column to datetime (important for time-series)
df["Date"] = pd.to_datetime(df["Date"])

# Step 2: Explore Data
print("=== Data Info ===")
print(df.info())

print("\n=== Summary Statistics ===")
print(df.describe())

print("\n=== Missing Values ===")
print(df.isnull().sum())

# Step 3: Line Plot - Steps Over Time
plt.figure(figsize=(10,5))
plt.plot(df["Date"], df["Steps"], marker="o", color="blue", label="Steps")
plt.title("Steps Over Time")
plt.xlabel("Date")
plt.ylabel("Steps")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Step 4: Line Plot - Heart Rate Trend
plt.figure(figsize=(10,5))
plt.plot(df["Date"], df["HeartRate"], marker="o", color="red", label="Heart Rate")
plt.title("Heart Rate Trend")
plt.xlabel("Date")
plt.ylabel("Heart Rate (bpm)")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Step 5: Steps with Moving Average (3-day window)
df["Steps_MA"] = df["Steps"].rolling(window=3).mean()  # 3-day moving average (change if needed)

plt.figure(figsize=(10,5))
plt.plot(df["Date"], df["Steps"], marker="o", color="blue", label="Steps")
plt.plot(df["Date"], df["Steps_MA"], color="orange", linewidth=2, label="Moving Average (3-day)")
plt.title("Steps with Moving Average")
plt.xlabel("Date")
plt.ylabel("Steps")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
