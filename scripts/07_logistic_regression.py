import pandas as pd
import statsmodels.formula.api as smf
import os
import numpy as np

# =====================
# 1. Paths
# =====================
data_path = r"D:\WVS_social_trust_project\output\wvs_china_germany_netherlands_clean.csv"
output_path = r"D:\WVS_social_trust_project\output"

os.makedirs(output_path, exist_ok=True)

# =====================
# 2. Load data
# =====================
df = pd.read_csv(data_path)

# =====================
# 3. Keep variables for regression
# =====================
reg_vars = [
    "social_trust",
    "education_group",
    "internet_use_label",
    "internet_use_reversed",
    "country",
    "age",
    "gender",
    "income_group"
]

reg_df = df[reg_vars].dropna().copy()

print("Regression sample size:", len(reg_df))

# =====================
# 4. Set categorical reference groups
# =====================
# Reference categories:
# country: Germany
# education: Low
# internet use: Never
# gender: Male
# income: Low

reg_df["country"] = pd.Categorical(
    reg_df["country"],
    categories=["Germany", "China", "Netherlands"],
    ordered=False
)

reg_df["education_group"] = pd.Categorical(
    reg_df["education_group"],
    categories=["Low", "Medium", "High"],
    ordered=False
)

reg_df["internet_use_label"] = pd.Categorical(
    reg_df["internet_use_label"],
    categories=["Never", "Less often", "Monthly", "Weekly", "Daily"],
    ordered=False
)

reg_df["gender"] = pd.Categorical(
    reg_df["gender"],
    categories=["Male", "Female"],
    ordered=False
)

reg_df["income_group"] = pd.Categorical(
    reg_df["income_group"],
    categories=["Low", "Medium", "High"],
    ordered=False
)

# =====================
# 5. Logistic regression models
# =====================

# Model 1: country only
model1 = smf.logit(
    formula="social_trust ~ C(country)",
    data=reg_df
).fit()

# Model 2: education + internet + country
model2 = smf.logit(
    formula="social_trust ~ C(education_group) + internet_use_reversed + C(country)",
    data=reg_df
).fit()

# Model 3: add controls
model3 = smf.logit(
    formula="social_trust ~ C(education_group) + internet_use_reversed + C(country) + age + C(gender) + C(income_group)",
    data=reg_df
).fit()

# Model 4: internet as categorical variable
model4 = smf.logit(
    formula="social_trust ~ C(education_group) + C(internet_use_label) + C(country) + age + C(gender) + C(income_group)",
    data=reg_df
).fit()

# =====================
# 6. Function to export results
# =====================
def export_logit_results(model, model_name):
    params = model.params
    conf = model.conf_int()
    pvalues = model.pvalues

    result = pd.DataFrame({
        "coef_log_odds": params,
        "odds_ratio": np.exp(params),
        "ci_lower_or": np.exp(conf[0]),
        "ci_upper_or": np.exp(conf[1]),
        "p_value": pvalues
    })

    result.to_csv(
        os.path.join(output_path, f"{model_name}_logit_results.csv"),
        encoding="utf-8-sig"
    )

    return result

res1 = export_logit_results(model1, "model1_country_only")
res2 = export_logit_results(model2, "model2_education_internet_country")
res3 = export_logit_results(model3, "model3_full_controls")
res4 = export_logit_results(model4, "model4_internet_categorical")

# =====================
# 7. Save model summaries as text
# =====================
with open(os.path.join(output_path, "logistic_regression_summaries.txt"), "w", encoding="utf-8") as f:
    f.write("Regression sample size: " + str(len(reg_df)) + "\n\n")

    f.write("MODEL 1: Country only\n")
    f.write(str(model1.summary()))
    f.write("\n\n")

    f.write("MODEL 2: Education + Internet + Country\n")
    f.write(str(model2.summary()))
    f.write("\n\n")

    f.write("MODEL 3: Full controls\n")
    f.write(str(model3.summary()))
    f.write("\n\n")

    f.write("MODEL 4: Internet categorical\n")
    f.write(str(model4.summary()))
    f.write("\n\n")

print("Logistic regression completed successfully.")
print("Regression sample size:", len(reg_df))