import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("data/Mall_Customers.csv")

# Set plot style
sns.set(style="whitegrid")

# Display first five rows
print(df.head())

# -------------------------------
# 1. Dataset Information
# -------------------------------
print("\nDataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())

# -------------------------------
# 2. Histograms
# -------------------------------
df.hist(figsize=(12,8))
plt.tight_layout()

plt.savefig("images/histogram.png")
plt.show()
plt.close()

# -------------------------------
# 3. Countplot for Gender
# -------------------------------
plt.figure(figsize=(6,4))
sns.countplot(x="Gender", data=df)
plt.title("Gender Distribution")

plt.savefig("images/gender_distribution.png")
plt.show()


# -------------------------------
# 4. Pairplot
# -------------------------------
sns.pairplot(df, hue="Gender")
plt.savefig("images/pair_plot.png")
plt.show()

# -------------------------------
# 5. Correlation Heatmap
# -------------------------------
plt.figure(figsize=(8,6))

numeric_df = df.select_dtypes(include=['number'])

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Heatmap")
plt.savefig("images/heatmap.png")
plt.show()