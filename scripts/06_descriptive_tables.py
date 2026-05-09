import pandas as pd
import os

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
# 3. Sample summary by country
# =====================
sample_by_country = df.groupby("country").size().rename("N_total")
valid_trust_by_country = df.groupby("country")["social_trust"].count().rename("N_valid_social_trust")
trust_mean_by_country = df.groupby("country")["social_trust"].mean().rename("social_trust_mean")

sample_summary = pd.concat(
    [sample_by_country, valid_trust_by_country, trust_mean_by_country],
    axis=1
)

sample_summary.loc["Total"] = [
    df.shape[0],
    df["social_trust"].count(),
    df["social_trust"].mean()
]

sample_summary.to_csv(
    os.path.join(output_path, "sample_summary_by_country.csv"),
    encoding="utf-8-sig"
)

# =====================
# 4. Missing values
# =====================
key_vars = [
    "social_trust",
    "education_group",
    "internet_use_label",
    "age",
    "gender",
    "income_group"
]

missing_table = pd.DataFrame({
    "missing_n": df[key_vars].isna().sum(),
    "missing_percent": df[key_vars].isna().mean()
})

missing_table.to_csv(
    os.path.join(output_path, "missing_values_key_variables.csv"),
    encoding="utf-8-sig"
)

# =====================
# 5. Table 1: descriptive statistics by country
# =====================
def prop_table(var, prefix):
    tab = pd.crosstab(df["country"], df[var], normalize="index")
    tab.columns = [f"{prefix}_{col}" for col in tab.columns]
    return tab

age_stats = df.groupby("country")["age"].agg(["mean", "std"])
age_stats.columns = ["age_mean", "age_sd"]

trust_stats = df.groupby("country")["social_trust"].mean().to_frame("social_trust_mean")

gender_props = prop_table("gender", "gender")
edu_props = prop_table("education_group", "education")
internet_props = prop_table("internet_use_label", "internet")
income_props = prop_table("income_group", "income")

table1 = pd.concat(
    [
        sample_by_country,
        trust_stats,
        age_stats,
        gender_props,
        edu_props,
        internet_props,
        income_props
    ],
    axis=1
)

table1.to_csv(
    os.path.join(output_path, "table1_descriptive_by_country.csv"),
    encoding="utf-8-sig"
)

# =====================
# 6. Social trust by education
# =====================
trust_by_edu = df.groupby("education_group")["social_trust"].agg(["mean", "count"])
trust_by_edu.columns = ["social_trust_mean", "valid_n"]

trust_by_edu.to_csv(
    os.path.join(output_path, "table2_social_trust_by_education.csv"),
    encoding="utf-8-sig"
)

# =====================
# 7. Social trust by internet use
# =====================
internet_order = ["Never", "Less often", "Monthly", "Weekly", "Daily"]

trust_by_internet = df.groupby("internet_use_label")["social_trust"].agg(["mean", "count"])
trust_by_internet.columns = ["social_trust_mean", "valid_n"]
trust_by_internet = trust_by_internet.reindex(internet_order)

trust_by_internet.to_csv(
    os.path.join(output_path, "table3_social_trust_by_internet.csv"),
    encoding="utf-8-sig"
)

# =====================
# 8. Country × Education
# =====================
trust_country_edu = df.groupby(["country", "education_group"])["social_trust"].agg(["mean", "count"])
trust_country_edu.columns = ["social_trust_mean", "valid_n"]

trust_country_edu.to_csv(
    os.path.join(output_path, "table4_social_trust_by_country_education.csv"),
    encoding="utf-8-sig"
)

# =====================
# 9. Country × Internet Use
# =====================
trust_country_internet = df.groupby(["country", "internet_use_label"])["social_trust"].agg(["mean", "count"])
trust_country_internet.columns = ["social_trust_mean", "valid_n"]

trust_country_internet.to_csv(
    os.path.join(output_path, "table5_social_trust_by_country_internet.csv"),
    encoding="utf-8-sig"
)

print("Descriptive tables saved successfully.")