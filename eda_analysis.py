import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("iris_dataset.csv")

# Display first rows
print("\nFirst 5 Rows:")
print(df.head())

# Dataset information
print("\nDataset Info:")
print(df.info())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Create histogram
df.hist(figsize=(10, 8))

# Save graph
plt.savefig("eda_chart.png")

print("\nEDA Completed Successfully!")
print("Chart saved as eda_chart.png")