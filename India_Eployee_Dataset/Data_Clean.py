import pandas as pd
import numpy as np

#load the dataset
df=pd.read_csv(r"C:\Users\Vansh Parmar\OneDrive\Attachments\Desktop\min\coding\Numpy_and_Pandas_Project\India_Eployee_Dataset\indian_employee_data.csv",encoding="latin1")
print(df.head())

#checking missing values
print("Missing values in each column")
print(df.isnull().sum())

#Handle Nan values
df['Salary (INR)']=df['Salary (INR)'].fillna(df['Salary (INR)'].mean())
df['Performance Rating']=df['Performance Rating'].fillna(df['Performance Rating'].mean())


#Handle inf,-inf values
df=df.replace([np.inf,-np.inf],np.nan)
df=df.fillna(df.mean(numeric_only=True))
print(df.isnull().sum())

#Handle duplicates
df=df.drop_duplicates()

#Handle -ve values
df['Salary (INR)']=np.where(df['Salary (INR)']<0,df['Salary (INR)'].mean(),df['Salary (INR)'])
df['Performance Rating']=np.where(df['Performance Rating']<0,df['Performance Rating'].mean(),df['Performance Rating'])
df['Experience (Years)']=np.where(df['Experience (Years)']<0,df['Experience (Years)'].mean(),df['Experience (Years)'])


#Handle high salaries
salary_mean=df['Salary (INR)'].mean(numeric_only=True)
salary_std=df['Salary (INR)'].std(numeric_only=True)
lower_bound=salary_mean-(3*salary_std)
upper_bound=salary_mean+(3*salary_std)

#remove rows where salary is to high or to low
df=df[(df['Salary (INR)']>lower_bound) & (df['Salary (INR)']<upper_bound)]

df.to_csv('Cleaned_indian_employee_data.csv',index=False)
print('Cleaned!!')

