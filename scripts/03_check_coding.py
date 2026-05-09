import pandas as pd

file_path = r"D:\WVS_social_trust_project\data\WVS_Cross-National_Wave_7_stata_v6_0.dta"

vars_needed = [
    "B_COUNTRY_ALPHA",
    "Q57",
    "Q275R",
    "Q206",
    "Q262",
    "Q260",
    "Q288R"
]

print("正在读取关键变量...")

df = pd.read_stata(
    file_path,
    columns=vars_needed,
    convert_categoricals=False
)

# 只保留目标国家
target = ["CHN", "DEU", "NLD"]
df = df[df["B_COUNTRY_ALPHA"].isin(target)].copy()

print("\n目标国家数据规模：")
print(df.shape)

print("\n各国样本量：")
print(df["B_COUNTRY_ALPHA"].value_counts())

print("\n==============================")
print("查看每个变量的原始取值分布")
print("==============================")

for var in vars_needed:
    print(f"\n--- {var} ---")
    print(df[var].value_counts(dropna=False).sort_index())

print("\n==============================")
print("按国家查看关键变量缺失情况")
print("==============================")

for country in target:
    sub = df[df["B_COUNTRY_ALPHA"] == country]
    print(f"\n--- {country} ---")
    print(sub[vars_needed].isna().sum())