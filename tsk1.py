import pandas as pd

# Create dataset
data = {
    'Hours': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Score': [35, 45, 48, 52, 60, 68, 75, 82, 88, 95]
}

# Convert into DataFrame
df = pd.DataFrame(data)

# Display first 5 rows
print("First 5 rows:")
print(df.head())

# Display basic statistics
print("\nData Statistics:")
print(df.describe())
