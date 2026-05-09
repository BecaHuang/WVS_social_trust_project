import pandas as pd
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt
import seaborn as sns
import os

# =====================
# 1. Paths
# =====================
data_path = r"D:\WVS_social_trust_project\output\wvs_china_germany_netherlands_clean.csv"
fig_path = r"D:\WVS_social_trust_project\figures"
output_path = r"D:\WVS_social_trust_project\output"

os.makedirs(fig_path, exist_ok=True)
os.makedirs(output_path, exist_ok=True)

# =====================
# 2. Load data
# =====================
df = pd.read_csv(data_path)

# =====================
# 3. Prepare regression data
# =====================
reg_vars = [
    "social_trust",
    "education_group",
    "internet_use_label",
    "country",
    "age",
    "gender",
    "income_group"
]

reg_df = df[reg_vars].dropna().copy()

# Reference categories
reg_df["country"] = pd.Categorical(
    reg_df["country"],
    categories=["Germany", "China", "Netherlands"]
)

reg_df["education_group"] = pd.Categorical(
    reg_df["education_group"],
    categories=["Low", "Medium", "High"]
)

reg_df["internet_use_label"] = pd.Categorical(
    reg_df["internet_use_label"],
    categories=["Never", "Less often", "Monthly", "Weekly", "Daily"]
)

reg_df["gender"] = pd.Categorical(
    reg_df["gender"],
    categories=["Male", "Female"]
)

reg_df["income_group"] = pd.Categorical(
    reg_df["income_group"],
    categories=["Low", "Medium", "High"]
)

# =====================
# 4. Fit Model 4
# =====================
model = smf.logit(
    formula="social_trust ~ C(education_group) + C(internet_use_label) + C(country) + age + C(gender) + C(income_group)",
    data=reg_df
).fit()

print("Model fitted successfully.")
print("Regression sample size:", len(reg_df))

# =====================
# 5. Predicted probabilities by education
# =====================
mean_age = reg_df["age"].mean()

edu_pred = pd.DataFrame({
    "education_group": ["Low", "Medium", "High"],
    "internet_use_label": ["Daily", "Daily", "Daily"],
    "country": ["Germany", "Germany", "Germany"],
    "age": [mean_age, mean_age, mean_age],
    "gender": ["Male", "Male", "Male"],
    "income_group": ["Medium", "Medium", "Medium"]
})

edu_pred["predicted_probability"] = model.predict(edu_pred)

edu_pred.to_csv(
    os.path.join(output_path, "predicted_probability_by_education.csv"),
    index=False,
    encoding="utf-8-sig"
)

plt.figure(figsize=(6, 4))
sns.barplot(
    data=edu_pred,
    x="education_group",
    y="predicted_probability",
    order=["Low", "Medium", "High"]
)
plt.ylim(0, 1)
plt.xlabel("Education level")
plt.ylabel("Predicted probability of social trust")
plt.title("Predicted Social Trust by Education Level")
plt.tight_layout()
plt.savefig(
    os.path.join(fig_path, "fig6_predicted_trust_by_education.png"),
    dpi=300
)
plt.close()

# =====================
# 6. Predicted probabilities by internet use
# =====================
internet_order = ["Never", "Less often", "Monthly", "Weekly", "Daily"]

internet_pred = pd.DataFrame({
    "education_group": ["Medium"] * 5,
    "internet_use_label": internet_order,
    "country": ["Germany"] * 5,
    "age": [mean_age] * 5,
    "gender": ["Male"] * 5,
    "income_group": ["Medium"] * 5
})

internet_pred["predicted_probability"] = model.predict(internet_pred)

internet_pred.to_csv(
    os.path.join(output_path, "predicted_probability_by_internet_use.csv"),
    index=False,
    encoding="utf-8-sig"
)

plt.figure(figsize=(7, 4))
sns.barplot(
    data=internet_pred,
    x="internet_use_label",
    y="predicted_probability",
    order=internet_order
)
plt.ylim(0, 1)
plt.xlabel("Internet use as information source")
plt.ylabel("Predicted probability of social trust")
plt.title("Predicted Social Trust by Internet Use")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(
    os.path.join(fig_path, "fig7_predicted_trust_by_internet_use.png"),
    dpi=300
)
plt.close()

print("Predicted probability figures saved successfully.")