import pandas as pd
filepath="data/statement.csv"
df=pd.read_csv(filepath)
print("Shape :", df.shape) #prints(rows,columns)
print("Columns :", df.columns) #returns column heading/lables
print("Data :", df.head()) #returns rows specified in paranthesis, default value is 5, it's a method so paranthesis mandatory.

total_income=df["Credit"].sum()
total_expense=df["Debit"].sum()
savings=total_income-total_expense
print("\nFinancial Summary")
print("-----------------------")
print("Total income :",total_income)
print("Total Expenses : ",total_expense)
print("Savings :",savings)
