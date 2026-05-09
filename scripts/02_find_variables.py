import pandas as pd
from pandas.io.stata import StataReader

file_path = r"D:\WVS_social_trust_project\data\WVS_Cross-National_Wave_7_stata_v6_0.dta"

print("正在读取变量标签，请稍等...")

# 用 pandas 的 StataReader 读取变量标签，避免 pyreadstat 编码错误
reader = StataReader(file_path)
var_labels_dict = reader.variable_labels()

labels = pd.DataFrame({
    "variable": list(var_labels_dict.keys()),
    "label": list(var_labels_dict.values())
})

print("\n==============================")
print("一、查看国家变量")
print("==============================")

country_df = pd.read_stata(
    file_path,
    columns=["B_COUNTRY", "B_COUNTRY_ALPHA"],
    convert_categoricals=False
)

print("\nB_COUNTRY_ALPHA 的前 30 个国家代码：")
print(country_df["B_COUNTRY_ALPHA"].value_counts().head(30))

print("\n目标国家样本量：")
target_countries = ["CHN", "DEU", "NLD"]
print(country_df[country_df["B_COUNTRY_ALPHA"].isin(target_countries)]["B_COUNTRY_ALPHA"].value_counts())

print("\n==============================")
print("二、按关键词搜索变量")
print("==============================")

def search_vars(keywords, title):
    print(f"\n--- {title} ---")
    pattern = "|".join(keywords)

    result = labels[
        labels["variable"].str.contains(pattern, case=False, na=False)
        | labels["label"].str.contains(pattern, case=False, na=False)
    ]

    if result.empty:
        print("没有找到明显匹配变量。")
    else:
        print(result.to_string(index=False))

search_vars(
    ["trust", "trusted", "careful"],
    "Social trust / 信任"
)

search_vars(
    ["education", "educational", "school", "university"],
    "Education / 教育"
)

search_vars(
    ["internet", "online", "social media", "web"],
    "Internet use / 互联网使用"
)

search_vars(
    ["age"],
    "Age / 年龄"
)

search_vars(
    ["sex", "gender"],
    "Gender / 性别"
)

search_vars(
    ["income"],
    "Income / 收入"
)

print("\n完成。")