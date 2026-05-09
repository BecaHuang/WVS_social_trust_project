# Education, Internet Use and Social Trust

## A Cross-National Analysis of China, Germany and the Netherlands Using World Values Survey Data

This project examines the relationship between education, internet use, and social trust in China, Germany, and the Netherlands using data from Wave 7 of the World Values Survey (WVS). The analysis uses Python to clean survey data, generate descriptive statistics and figures, and estimate logistic regression models predicting social trust.

## 1. Research Question

The project addresses the following research questions:

1. How does social trust vary across China, Germany, and the Netherlands?
2. Is education associated with higher social trust?
3. Is internet use as an information source associated with social trust?
4. Do cross-national differences in social trust remain after controlling for individual-level characteristics?

## 2. Data

The analysis uses Wave 7 cross-national data from the World Values Survey.

The original data file used in this project is:

```text
WVS_Cross-National_Wave_7_stata_v6_0.dta
```

The analysis focuses on respondents from three countries:

| Country | Sample size |
|---|---:|
| China | 3,036 |
| Germany | 1,528 |
| Netherlands | 2,145 |
| Total | 6,709 |

Due to data access and redistribution considerations, the raw WVS data file is not included in this repository. Users should download the original WVS Wave 7 data from the official World Values Survey website.

## 3. Variables

### Dependent variable

The dependent variable is social trust, based on WVS question Q57:

| Original response | Coding |
|---|---:|
| Most people can be trusted | 1 |
| Need to be very careful | 0 |

Thus, social trust is coded as a binary outcome.

### Key independent variables

| Concept | WVS variable | Coding |
|---|---|---|
| Country | B_COUNTRY_ALPHA | China, Germany, Netherlands |
| Education | Q275R | Low, Medium, High |
| Internet use | Q206 | Never, Less often, Monthly, Weekly, Daily |

For internet use, a reversed numeric variable was also created:

| Internet use | Reversed score |
|---|---:|
| Never | 1 |
| Less often | 2 |
| Monthly | 3 |
| Weekly | 4 |
| Daily | 5 |

### Control variables

| Concept | WVS variable | Coding |
|---|---|---|
| Age | Q262 | Continuous variable |
| Gender | Q260 | Male, Female |
| Income group | Q288R | Low, Medium, High |

Negative WVS missing-value codes such as -5, -4, -3, -2, and -1 were recoded as missing values.

## 4. Project Structure

```text
WVS_social_trust_project/
├── data/
│   └── WVS_Cross-National_Wave_7_stata_v6_0.dta
├── scripts/
│   ├── 01_check_wvs_data.py
│   ├── 02_find_variables.py
│   ├── 03_check_coding.py
│   ├── 04_clean_wvs_data.py
│   ├── 05_descriptive_figures.py
│   ├── 06_descriptive_tables.py
│   ├── 07_logistic_regression.py
│   ├── 08_make_regression_table.py
│   └── 09_predicted_probabilities.py
├── output/
│   ├── wvs_china_germany_netherlands_clean.csv
│   ├── sample_summary_by_country.csv
│   ├── missing_values_key_variables.csv
│   ├── table1_descriptive_by_country.csv
│   ├── table2_social_trust_by_education.csv
│   ├── table3_social_trust_by_internet.csv
│   ├── table4_social_trust_by_country_education.csv
│   ├── table5_social_trust_by_country_internet.csv
│   ├── table6_logistic_regression_results.csv
│   ├── predicted_probability_by_education.csv
│   └── predicted_probability_by_internet_use.csv
├── figures/
│   ├── fig1_social_trust_by_country.png
│   ├── fig2_social_trust_by_education.png
│   ├── fig3_social_trust_by_internet_use.png
│   ├── fig4_social_trust_country_education.png
│   ├── fig5_social_trust_country_internet.png
│   ├── fig6_predicted_trust_by_education.png
│   └── fig7_predicted_trust_by_internet_use.png
├── README.md
└── requirements.txt
```

## 5. Methods

The project uses the following methods:

1. Data cleaning and variable recoding
2. Descriptive statistics by country
3. Descriptive visualizations
4. Logistic regression models predicting social trust
5. Predicted probability plots based on the logistic regression results

Because the dependent variable is binary, logistic regression is used as the main modeling strategy.

The full regression sample includes 5,952 respondents after listwise deletion of missing values on variables used in the models.

## 6. Main Results

### Descriptive findings

Social trust varies across the three countries:

| Country | Proportion reporting social trust |
|---|---:|
| China | 0.654 |
| Germany | 0.460 |
| Netherlands | 0.612 |

The descriptive results show that social trust is highest in China, followed by the Netherlands and Germany.

Education is positively associated with social trust. Respondents with high levels of education report higher levels of social trust than respondents with low or medium levels of education.

Internet use is also associated with social trust, but the relationship is not strictly linear. Respondents who never use the internet as an information source report the lowest level of social trust, while monthly, weekly, and daily users show higher levels of trust.

### Logistic regression findings

The main logistic regression model controls for country, education, internet use, age, gender, and income.

Key results from the full model include:

| Variable | Odds Ratio | Interpretation |
|---|---:|---|
| Medium education | 1.481 | Higher odds of social trust than low education |
| High education | 2.984 | Much higher odds of social trust than low education |
| Internet use frequency | 1.064 | Higher internet use is associated with slightly higher odds of social trust |
| China | 3.628 | Higher odds of social trust than Germany |
| Netherlands | 1.758 | Higher odds of social trust than Germany |
| Medium income | 1.314 | Higher odds of social trust than low income |
| High income | 1.657 | Higher odds of social trust than low income |

In the categorical internet-use model, monthly, weekly, and daily internet users have significantly higher odds of social trust than respondents who never use the internet as an information source. However, the relationship is not monotonic.

### Predicted probabilities

Predicted probabilities from the logistic regression model show that social trust increases with education:

| Education | Predicted probability of social trust |
|---|---:|
| Low | 0.329 |
| Medium | 0.417 |
| High | 0.590 |

Predicted probabilities by internet use show a positive but non-linear pattern:

| Internet use | Predicted probability of social trust |
|---|---:|
| Never | 0.354 |
| Less often | 0.401 |
| Monthly | 0.471 |
| Weekly | 0.433 |
| Daily | 0.417 |

## 7. Software and Packages

This project was conducted in Python.

Main packages used:

```text
pandas
numpy
matplotlib
seaborn
statsmodels
pyreadstat
openpyxl
```

## 8. How to Run the Project

After downloading the WVS Wave 7 Stata data file and placing it in the `data/` folder, run the scripts in the following order:

```bash
python scripts/01_check_wvs_data.py
python scripts/02_find_variables.py
python scripts/03_check_coding.py
python scripts/04_clean_wvs_data.py
python scripts/05_descriptive_figures.py
python scripts/06_descriptive_tables.py
python scripts/07_logistic_regression.py
python scripts/08_make_regression_table.py
python scripts/09_predicted_probabilities.py
```

The cleaned data, tables, regression outputs, and predicted probabilities will be saved in the `output/` folder. Figures will be saved in the `figures/` folder.

## 9. Notes

This project is an independent quantitative research project for academic and portfolio purposes.

The results should be interpreted as statistical associations rather than causal effects, because the analysis is based on cross-sectional observational survey data.

The raw WVS data file is not included in the repository. Users should download the original data from the official World Values Survey website.

## 10. Author

Linda Martin  
Independent Research Project