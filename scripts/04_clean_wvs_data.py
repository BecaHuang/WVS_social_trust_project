import pandas as pd
import numpy as np

# 文件路径
file_path = r"D:\WVS_social_trust_project\data\WVS_Cross-National_Wave_7_stata_v6_0.dta"

# 需要使用的原始变量
vars_needed = [
    "B_COUNTRY_ALPHA",
    "Q57",     # Social trust
    "Q275R",   # Education recoded into 3 groups
    "Q206",    # Information source: Internet
    "Q262",    # Age
    "Q260",    # Sex
    "Q288R"    # Income level recoded
]

print("正在读取关键变量...")

df = pd.read_stata(
    file_path,
    columns=vars_needed,
    convert_categoricals=False
)

# 只保留目标国家
target_countries = ["CHN", "DEU", "NLD"]
df = df[df["B_COUNTRY_ALPHA"].isin(target_countries)].copy()

print("目标国家原始样本量：")
print(df["B_COUNTRY_ALPHA"].value_counts())

# 把 WVS 的负数缺失编码统一转成 NaN
missing_codes = [-5, -4, -3, -2, -1]

for col in ["Q57", "Q275R", "Q206", "Q262", "Q260", "Q288R"]:
    df[col] = df[col].replace(missing_codes, np.nan)

# 创建分析变量
clean = pd.DataFrame()

# 国家
clean["country_code"] = df["B_COUNTRY_ALPHA"]

clean["country"] = clean["country_code"].map({
    "CHN": "China",
    "DEU": "Germany",
    "NLD": "Netherlands"
})

# 社会信任：1 = Most people can be trusted; 0 = Need to be very careful
clean["social_trust"] = df["Q57"].map({
    1: 1,
    2: 0
})

# 教育水平：三组
clean["education_group_num"] = df["Q275R"]

clean["education_group"] = df["Q275R"].map({
    1: "Low",
    2: "Medium",
    3: "High"
})

# 互联网使用：原始变量
clean["internet_use_raw"] = df["Q206"]

clean["internet_use_label"] = df["Q206"].map({
    1: "Daily",
    2: "Weekly",
    3: "Monthly",
    4: "Less often",
    5: "Never"
})

# 反向互联网使用变量：数值越高，使用越频繁
clean["internet_use_reversed"] = df["Q206"].map({
    1: 5,
    2: 4,
    3: 3,
    4: 2,
    5: 1
})

# 年龄
clean["age"] = df["Q262"]

# 性别
clean["gender_num"] = df["Q260"]

clean["gender"] = df["Q260"].map({
    1: "Male",
    2: "Female"
})

# 收入三分类
clean["income_group_num"] = df["Q288R"]

clean["income_group"] = df["Q288R"].map({
    1: "Low",
    2: "Medium",
    3: "High"
})

print("\n清洗后数据规模：")
print(clean.shape)

print("\n清洗后各国样本量：")
print(clean["country"].value_counts())

print("\n关键变量缺失值：")
print(clean.isna().sum())

print("\n社会信任比例，按国家：")
trust_by_country = clean.groupby("country")["social_trust"].mean().sort_values(ascending=False)
print(trust_by_country)

print("\n教育水平分布：")
print(pd.crosstab(clean["country"], clean["education_group"], normalize="index"))

print("\n互联网使用分布：")
print(pd.crosstab(clean["country"], clean["internet_use_label"], normalize="index"))

# 保存清洗后的数据
output_path = r"D:\WVS_social_trust_project\output\wvs_china_germany_netherlands_clean.csv"
clean.to_csv(output_path, index=False, encoding="utf-8-sig")

print("\n清洗后的数据已保存到：")
print(output_path)