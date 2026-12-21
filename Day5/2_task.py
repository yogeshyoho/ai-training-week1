import pandas as pd
df = pd.read_csv("clean_data.csv")

cols = ["age", "experience", "salary", "performance"]
print(df[cols].agg(["mean", "median", "min", "max", "std"]))

print(df.groupby("department")["salary"].agg(["count", "mean", "max"]))

corr = df[cols].corr()
print(corr)

budget = pd.DataFrame({
    "department": ["IT", "HR", "Sales", "Finance", "Marketing"],
    "budget": [50000000, 9000000, 32000000, 16000000, 13000000]
})
total = df.groupby("department")["salary"].sum().reset_index()
result = pd.merge(total, budget, on="department")
result["used_percent"] = result["salary"] / result["budget"] * 100
print(result)
print("Highest paid department:", df.groupby("department")["salary"].mean().idxmax())
print("Experience vs salary:", round(df["experience"].corr(df["salary"]), 2))
print("Contract employees %:", round((df["contract_type"] == "Contract").mean() * 100, 1))
print("Department with most employees:", df["department"].value_counts().idxmax(), df["department"].value_counts().max())
top = result.loc[result["used_percent"].idxmax()]
print("Most budget used:", top["department"], round(top["used_percent"], 1))

# bonus
print(pd.pivot_table(df, values="salary", index="department", columns="contract_type"))
