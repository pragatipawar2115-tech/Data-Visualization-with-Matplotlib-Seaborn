import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("student_performance.csv")
sns.set_theme(style="whitegrid")

# Histogram
sns.histplot(df["Math_Marks"], bins=6, kde=True)
plt.title("Math Marks Distribution")
plt.savefig("histogram.png"); plt.show(); plt.close()

# Box plot
sns.boxplot(data=df[["Math_Marks","Science_Marks","English_Marks"]])
plt.title("Marks Box Plot")
plt.savefig("boxplot.png"); plt.show(); plt.close()

# Correlation matrix and heatmap
corr = df[["Study_Hours","Attendance","Math_Marks","Science_Marks","English_Marks"]].corr()
print(corr.round(2))
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("heatmap.png"); plt.show(); plt.close()

# Scatter plot
sns.scatterplot(data=df, x="Study_Hours", y="Math_Marks")
plt.title("Study Hours vs Math Marks")
plt.savefig("scatterplot.png"); plt.show()

print("Charts saved: histogram.png, boxplot.png, heatmap.png, scatterplot.png")
