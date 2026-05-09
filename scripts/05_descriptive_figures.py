import pandas as pd
import matplotlib.pyplot as plt

# 读取清洗后的数据
file_path = r"D:\WVS_social_trust_project\output\wvs_china_germany_netherlands_clean.csv"
df = pd.read_csv(file_path)

# 删除社会信任缺失值
df_trust = df.dropna(subset=["social_trust"]).copy()

# 设置国家顺序
country_order = ["China", "Germany", "Netherlands"]

# ==============================
# 图 1：各国社会信任比例
# ==============================

trust_country = (
    df_trust
    .groupby("country")["social_trust"]
    .mean()
    .reindex(country_order)
)

plt.figure(figsize=(7, 5))
trust_country.plot(kind="bar")
plt.title("Social Trust by Country")
plt.ylabel("Proportion saying most people can be trusted")
plt.xlabel("Country")
plt.ylim(0, 1)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(r"D:\WVS_social_trust_project\figures\fig1_social_trust_by_country.png", dpi=300)
plt.close()

print("\nFigure 1 saved: fig1_social_trust_by_country.png")
print(trust_country)


# ==============================
# 图 2：教育水平与社会信任
# ==============================

education_order = ["Low", "Medium", "High"]

df_edu = df.dropna(subset=["social_trust", "education_group"]).copy()

trust_edu = (
    df_edu
    .groupby("education_group")["social_trust"]
    .mean()
    .reindex(education_order)
)

plt.figure(figsize=(7, 5))
trust_edu.plot(kind="bar")
plt.title("Social Trust by Education Level")
plt.ylabel("Proportion saying most people can be trusted")
plt.xlabel("Education level")
plt.ylim(0, 1)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(r"D:\WVS_social_trust_project\figures\fig2_social_trust_by_education.png", dpi=300)
plt.close()

print("\nFigure 2 saved: fig2_social_trust_by_education.png")
print(trust_edu)


# ==============================
# 图 3：互联网使用与社会信任
# ==============================

internet_order = ["Never", "Less often", "Monthly", "Weekly", "Daily"]

df_net = df.dropna(subset=["social_trust", "internet_use_label"]).copy()

trust_net = (
    df_net
    .groupby("internet_use_label")["social_trust"]
    .mean()
    .reindex(internet_order)
)

plt.figure(figsize=(8, 5))
trust_net.plot(kind="bar")
plt.title("Social Trust by Internet Use as Information Source")
plt.ylabel("Proportion saying most people can be trusted")
plt.xlabel("Internet use as information source")
plt.ylim(0, 1)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(r"D:\WVS_social_trust_project\figures\fig3_social_trust_by_internet_use.png", dpi=300)
plt.close()

print("\nFigure 3 saved: fig3_social_trust_by_internet_use.png")
print(trust_net)


# ==============================
# 图 4：各国 × 教育水平
# ==============================

trust_country_edu = (
    df_edu
    .groupby(["country", "education_group"])["social_trust"]
    .mean()
    .unstack()
    .reindex(country_order)
)

trust_country_edu = trust_country_edu[education_order]

plt.figure(figsize=(8, 5))
trust_country_edu.plot(kind="bar")
plt.title("Social Trust by Country and Education Level")
plt.ylabel("Proportion saying most people can be trusted")
plt.xlabel("Country")
plt.ylim(0, 1)
plt.xticks(rotation=0)
plt.legend(title="Education level")
plt.tight_layout()
plt.savefig(r"D:\WVS_social_trust_project\figures\fig4_social_trust_country_education.png", dpi=300)
plt.close()

print("\nFigure 4 saved: fig4_social_trust_country_education.png")
print(trust_country_edu)


# ==============================
# 图 5：各国 × 互联网使用
# ==============================

trust_country_net = (
    df_net
    .groupby(["country", "internet_use_label"])["social_trust"]
    .mean()
    .unstack()
    .reindex(country_order)
)

trust_country_net = trust_country_net[internet_order]

plt.figure(figsize=(9, 5))
trust_country_net.plot(kind="bar")
plt.title("Social Trust by Country and Internet Use")
plt.ylabel("Proportion saying most people can be trusted")
plt.xlabel("Country")
plt.ylim(0, 1)
plt.xticks(rotation=0)
plt.legend(title="Internet use", bbox_to_anchor=(1.05, 1), loc="upper left")
plt.tight_layout()
plt.savefig(r"D:\WVS_social_trust_project\figures\fig5_social_trust_country_internet.png", dpi=300)
plt.close()

print("\nFigure 5 saved: fig5_social_trust_country_internet.png")
print(trust_country_net)

print("\nAll figures have been saved to the figures folder.")