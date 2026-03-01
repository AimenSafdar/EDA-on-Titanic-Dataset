import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("titanic_cleaned.csv")
print(df.head())
print(df.info())

#Overall survival rate
survival_rate = df["Survived"].mean()*100
print(f"overall survival rate: {survival_rate:.2f}%")


#Survival by gender
gender_survival = df.groupby("Sex")["Survived"].mean()*100
print("\n survival rate by gender:")
print(gender_survival)

#survival by passenger class
class_survival = df.groupby("Pclass")["Survived"].mean()*100
print("\n survival rate by class:")
print(class_survival)

#Overall survival pie chart
import matplotlib.pyplot as plt

# Overall survival counts
survival_counts = df["Survived"].value_counts()

# Plot pie chart
plt.figure(figsize=(6,6))
plt.pie(survival_counts, labels=["Did Not Survive","Survived"], autopct="%1.1f%%", colors=["#FF6F61","#6BCB77"])
plt.title("Overall Survival Rate")
plt.show()

#survival by gender
import seaborn as sns

plt.figure(figsize=(6,4))
sns.barplot(x="Sex", y="Survived", data=df, palette="pastel")
plt.title("Survival Rate by Gender")
plt.ylabel("Survival Rate (0-1)")
plt.show()

#survivsl by class
plt.figure(figsize=(6,4))
sns.barplot(x="Pclass", y="Survived", data=df, palette="muted")
plt.title("Survival Rate by Passenger Class")
plt.ylabel("Survival Rate (0-1)")
plt.show()

##using heatmap

plt.figure(figsize=(8,6))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()
