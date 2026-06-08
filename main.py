import pandas as pd
data = {
    "Id": [1, 2, 3, 4],
    "Name": ["Pankaj", "Meghna", "David", "Lisa"],
    "Role": ["CEO", None, None, None],
    "Salary": [100, 200, None, None]
}
df = pd.DataFrame(data)
print("DataFrame")
print(df)
print("\nFirst 2 Rows")
print(df.head(2))
print("\nLast 2 Rows")
print(df.tail(2))
print("\nTotal Null Values")
print(df.isnull().sum().sum())
print("\nDataFrame Information")
print(df.info())
print("\nRows without Null Values")
df1 = df.dropna()
print(df1)
print("\nColumns without Null Values")
df2 = df.dropna(axis=1)
print(df2)
df["Salary"] = df["Salary"].fillna(300)
print("\nAfter Filling Salary")
print(df)
df["Role"] = df["Role"].fillna("CEO")
print("\nAfter Filling Role")
print(df)