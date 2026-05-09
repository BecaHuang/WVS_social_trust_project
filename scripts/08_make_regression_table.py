import pandas as pd
import os

output_path = r"D:\WVS_social_trust_project\output"

files = {
    "Model 1": "model1_country_only_logit_results.csv",
    "Model 2": "model2_education_internet_country_logit_results.csv",
    "Model 3": "model3_full_controls_logit_results.csv",
    "Model 4": "model4_internet_categorical_logit_results.csv"
}

tables = []

for model_name, file_name in files.items():
    path = os.path.join(output_path, file_name)
    df = pd.read_csv(path, index_col=0)

    df_model = df[["odds_ratio", "p_value"]].copy()
    df_model.columns = [f"{model_name}_OR", f"{model_name}_p"]

    tables.append(df_model)

reg_table = pd.concat(tables, axis=1)

# Round numbers for readability
for col in reg_table.columns:
    if col.endswith("_OR"):
        reg_table[col] = reg_table[col].round(3)
    if col.endswith("_p"):
        reg_table[col] = reg_table[col].apply(lambda x: "<0.001" if x < 0.001 else round(x, 3))

reg_table.to_csv(
    os.path.join(output_path, "table6_logistic_regression_results.csv"),
    encoding="utf-8-sig"
)

print("Regression table saved successfully.")