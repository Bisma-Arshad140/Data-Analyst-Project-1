import pandas as pd

df = pd.read_excel("Dataset for Data Analytics.xlsx")


duplicates = df.duplicated().sum()

print("Duplicate Rows:", duplicates)
print(df.isnull().sum())

print(df.dtypes)
df["CouponCode"] = df["CouponCode"].fillna("No Coupon")

print("CouponCode:", df["CouponCode"].isnull().sum())
df.to_excel("Cleaned_Dataset.xlsx", index=False)