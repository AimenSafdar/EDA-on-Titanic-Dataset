# Titanic EDA Project

## Objective
Perform Exploratory Data Analysis (EDA) on the Titanic dataset to understand survival patterns and the key factors affecting passenger survival.

## Dataset
Source: [Kaggle Titanic - Machine Learning from Disaster](https://www.kaggle.com/competitions/titanic)  
- 891 rows, 12 columns  
- Columns include: PassengerId, Pclass, Name, Sex, Age, SibSp, Parch, Ticket, Fare, Cabin, Embarked, Survived  

## Steps Performed

1. **Data Cleaning**
   - Filled missing Age values with median
   - Filled missing Embarked values with mode
   - Dropped Cabin column (too many missing values)

2. **Feature Engineering (Bonus)**
   - Created `FamilySize` = SibSp + Parch + 1
   - Created `IsAlone` column

3. **Survival Analysis**
   - Overall survival rate
   - Survival by gender
   - Survival by passenger class

4. **Visualization**
   - Pie chart for overall survival
   - Bar charts for survival by gender and class
   - Heatmap for correlation
   - Scatter plots for numeric relationships

## Key Insights
- Overall survival rate: ~38%
- Women had a much higher survival rate than men (~75% vs ~20%)
- 1st class passengers had highest survival (~62%), 3rd class lowest (~24%)
- Children survived more than adults, passengers traveling alone had lower survival

## Tools Used
- Python (Pandas, Matplotlib, Seaborn)
- VS Code

