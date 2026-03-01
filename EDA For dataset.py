import pandas as pd

 
df = pd.read_csv("train.csv")
print(df.head())
print(df.info())
print(df.isnull().sum())

#Handling missing values
#filling age column with median 
df["Age"].fillna(df["Age"].median(), inplace=True)
#Filling embarked column with mode
df["Embarked"].fillna(df["Embarked"].mode()[0], inplace=True)
#doing drop column for cabin becuase it has too many missing values
df.drop("Cabin", axis=1, inplace=True)

##Checking if the code was true or not
print(df.isnull().sum())
# Save cleaned dataset
df.to_csv("titanic_cleaned.csv", index=False)

print("Cleaned dataset saved successfully.")