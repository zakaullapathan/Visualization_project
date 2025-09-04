
# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
# Replace with your file path
df = pd.read_csv(r"C:\Users\Zakaulla\Downloads\Data Set\AutoInsurance.csv")

df.head()


df.tail()

df.shape

df.info()

df.isnull().sum()


duplicate = df.duplicated()


print(df.duplicated().sum())


df['fare'].max

df['fare'].min()


df.loc[5]


# ------------------ Line Plot ------------------
plt.figure(figsize=(8,5))
sns.lineplot(data=df, x="Months Since Policy Inception", y="Customer Lifetime Value")
plt.title("Line Plot - Policy Inception vs CLV")
plt.show()

# ------------------ Pie Chart ------------------
plt.figure(figsize=(6,6))
df['Gender'].value_counts().plot.pie(autopct='%1.1f%%', startangle=90, colors=["skyblue","lightcoral"])
plt.title("Pie Chart - Gender Distribution")
plt.ylabel("")
plt.show()

# ------------------ Bar Plot ------------------
plt.figure(figsize=(8,5))
sns.barplot(data=df, x="Marital Status", y="Income", estimator=sum, ci=None, palette="Set2")
plt.title("Bar Plot - Income by Marital Status")
plt.show()

# ------------------ Box Plot ------------------
plt.figure(figsize=(8,5))
sns.boxplot(data=df, x="Education", y="Customer Lifetime Value", palette="Set3")
plt.title("Box Plot - CLV by Education")
plt.xticks(rotation=45)
plt.show()

# ------------------ Histogram ------------------
plt.figure(figsize=(8,5))
sns.histplot(df["Monthly Premium Auto"], bins=20, kde=True, color="teal")
plt.title("Histogram - Monthly Premium Auto")
plt.show()

# ------------------ Heatmap ------------------
plt.figure(figsize=(10,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Heatmap - Correlation Matrix")
plt.show()

# ------------------ Scatter Plot ------------------
plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x="Income", y="Customer Lifetime Value", hue="Gender")
plt.title("Scatter Plot - Income vs CLV")
plt.show()

# ------------------ Violin Plot ------------------
plt.figure(figsize=(8,5))
sns.violinplot(data=df, x="EmploymentStatus", y="Total Claim Amount", palette="muted")
plt.title("Violin Plot - Claim Amount by Employment Status")
plt.xticks(rotation=45)
plt.show()

# ------------------ Count Plot ------------------
plt.figure(figsize=(8,5))
sns.countplot(data=df, x="Vehicle Size", palette="pastel")
plt.title("Count Plot - Vehicle Size Distribution")
plt.show()

# ------------------ Correlation Plot ------------------
plt.figure(figsize=(10,6))
sns.heatmap(df.corr(numeric_only=True), cmap="YlGnBu", annot=True)
plt.title("Correlation Plot")
plt.show()

# ------------------ Pair Plot ------------------
sns.pairplot(df[["Income", "Customer Lifetime Value", "Total Claim Amount", "Monthly Premium Auto"]], diag_kind="kde")
plt.suptitle("Pair Plot", y=1.02)
plt.show()

