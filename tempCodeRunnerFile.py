import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load the dataset
file_path = 'preprocessed_dataset.csv'  # Replace with actual file path
df = pd.read_csv(file_path)

# Step 1: Analyze Missing Values
missing_values = df.isnull().sum()
print("Missing Values in Each Column:")
print(missing_values)

# Step 2: Analyze Distributions
# Numerical Features
df.hist(bins=20, figsize=(15, 10))
plt.suptitle("Distributions of Numerical Features", y=1.02)
plt.tight_layout()
plt.show()

# Categorical Features
categorical_columns = df.select_dtypes(include=['object', 'category']).columns
for col in categorical_columns:
    sns.countplot(data=df, y=col, order=df[col].value_counts().index)
    plt.title(f"Distribution of {col}")
    plt.show()

# Step 3: Correlation Matrix
correlation_matrix = df.corr()

# Plot the heatmap
plt.figure(figsize=(12, 10))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Correlation Matrix of Numerical Features")
plt.show()