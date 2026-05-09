import pandas as pd

# 数据文件路径
file_path = r"D:\WVS_social_trust_project\data\WVS_Cross-National_Wave_7_stata_v6_0.dta"

# 只读取变量名和基本信息
print("正在读取 WVS 数据，请稍等...")

df = pd.read_stata(file_path, convert_categoricals=False)

print("数据读取成功！")
print("数据行数和列数：")
print(df.shape)

print("\n前 20 个变量名：")
print(df.columns[:20].tolist())

print("\n所有国家/地区变量可能是 B_COUNTRY 或 B_COUNTRY_ALPHA。下面先查看相关变量：")
country_vars = [col for col in df.columns if "COUNTRY" in col.upper()]
print(country_vars)

print("\n查看前几行：")
print(df.head())