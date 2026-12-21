import pandas as pd

df = pd.read_csv("raw_data.csv")
rows = len(df)
missing = df.isnull().sum().sum()
dups = df.duplicated().sum()

df = df.drop_duplicates()
for col in ["department", "city", "gender", "contract_type"]:
    df[col] = df[col].str.strip().str.title()
df["department"] = df["department"].replace({"It": "IT", "Hr": "HR"})
df["salary"] = pd.to_numeric(df["salary"])
df["join_date"] = pd.to_datetime(df["join_date"])
df["age"] = df["age"].fillna(df["age"].median())       
df["salary"] = df["salary"].fillna(df["salary"].median())
df["city"] = df["city"].fillna("Unknown")               
df["performance"] = df["performance"].fillna(df["performance"].mode()[0])
q1 = df["salary"].quantile(0.25)
q3 = df["salary"].quantile(0.75)
iqr = q3 - q1
df["salary"] = df["salary"].clip(q1 - 1.5 * iqr, q3 + 1.5 * iqr)
print("Rows:", rows, "->", len(df))
print("Missing:", missing, "->", df.isnull().sum().sum())
print("Duplicates:", dups, "->", df.duplicated().sum())
df.to_csv("clean_data.csv", index=False)
