import nbformat as nbf

nb = nbf.v4.new_notebook()

cells = []

# Title and Context
cells.append(nbf.v4.new_markdown_cell("""# Anti-Gravity Technology Analysis
**Project Context:** Analysis of Anti-Gravity & Electromagnetic Levitation Research Data.
**Goal:** Deep dive into experimental data involving gravitational forces, magnetic flux, altitude, power, temperature, and material types to draw meaningful insights."""))

# PHASE 1: Data Understanding
cells.append(nbf.v4.new_markdown_cell("""## PHASE 1 — Data Understanding
Loading the dataset and displaying basic information:
- Shape of data
- Data types
- First 10 rows
- Statistical summary"""))

cells.append(nbf.v4.new_code_cell("""import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import statsmodels.api as sm
from statsmodels.formula.api import ols

# Set style for plots
sns.set_theme(style="whitegrid")

# Load raw dataset
df_raw = pd.read_csv('raw_antigravity_data.csv')

# Shape
print(f"Dataset Shape: {df_raw.shape}")

# Data Types
print("\\nData Types:")
print(df_raw.dtypes)

# First 10 rows
display(df_raw.head(10))

# Statistical summary
display(df_raw.describe())
"""))

# PHASE 2: Data Cleaning
cells.append(nbf.v4.new_markdown_cell("""## PHASE 2 — Data Cleaning
Performing a full data audit:
1. Handle missing values (imputation based on column type)
2. Remove duplicate records
3. Fix incorrect data types
4. Handle outliers using IQR
5. Normalize/standardize numerical columns"""))

cells.append(nbf.v4.new_code_cell("""# Copy data for cleaning
df = df_raw.copy()

# 1. Remove duplicate records
df.drop_duplicates(inplace=True)
print(f"Shape after duplicate removal: {df.shape}")

# 2. Fix incorrect data types (Timestamp)
df['Timestamp'] = pd.to_datetime(df['Timestamp'], errors='coerce')
# For 'NaT' (was 'Unknown'), impute with median date
median_date = df['Timestamp'].dropna().median()
df['Timestamp'].fillna(median_date, inplace=True)

# 3. Detect and handle missing values
# Continuous numeric variables: impute with median
for col in ['Power_Consumption_W', 'Magnetic_Flux_Density_T']:
    median_val = df[col].median()
    df[col].fillna(median_val, inplace=True)

# 4. Handle outliers using IQR (Focus on Gravitational_Force_N where we injected extreme outliers)
def remove_outliers_iqr(dataframe, column):
    Q1 = dataframe[column].quantile(0.25)
    Q3 = dataframe[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    return dataframe[(dataframe[column] >= lower_bound) & (dataframe[column] <= upper_bound)]

df = remove_outliers_iqr(df, 'Gravitational_Force_N')
print(f"Shape after IQR outlier removal for Gravity: {df.shape}")

# 5. Normalize/Standardize numerical columns
# Using standard scaling (Z-score) on Power_Consumption_W for demonstration
df['Power_Consumption_W_Std'] = (df['Power_Consumption_W'] - df['Power_Consumption_W'].mean()) / df['Power_Consumption_W'].std()

# Save cleaned dataset
df.to_csv('cleaned_antigravity_data.csv', index=False)
print("Cleaned dataset saved to 'cleaned_antigravity_data.csv'.")
"""))

# PHASE 3: Deep Exploration
cells.append(nbf.v4.new_markdown_cell("""## PHASE 3 — Deep Exploration
Answering key analytical questions."""))

cells.append(nbf.v4.new_code_cell("""# Q1: Which material type achieves the highest levitation altitude?
plt.figure(figsize=(10, 6))
sns.boxplot(x='Material_Type', y='Altitude_of_Levitation_m', data=df)
plt.title('Levitation Altitude by Material Type')
plt.show()

best_material = df.groupby('Material_Type')['Altitude_of_Levitation_m'].mean().idxmax()
print(f"Material achieving the highest average altitude: {best_material}")
"""))

cells.append(nbf.v4.new_code_cell("""# Q2: Correlation between power consumption and levitation height?
plt.figure(figsize=(8, 6))
sns.scatterplot(x='Power_Consumption_W', y='Altitude_of_Levitation_m', data=df, alpha=0.5)
plt.title('Power Consumption vs. Levitation Altitude')
plt.show()

corr = df['Power_Consumption_W'].corr(df['Altitude_of_Levitation_m'])
print(f"Correlation coefficient: {corr:.4f}")
"""))

cells.append(nbf.v4.new_code_cell("""# Q3: Which lab location has the highest experiment success rate?
# Convert Success to 1, Failure to 0 for mean calculation
df['Success_Flag'] = (df['Experiment_Status'] == 'Success').astype(int)

lab_success = df.groupby('Lab_Location')['Success_Flag'].mean().sort_values(ascending=False)
display(lab_success)

plt.figure(figsize=(8, 5))
lab_success.plot(kind='bar', color='skyblue')
plt.title('Success Rate by Lab Location')
plt.ylabel('Success Rate')
plt.xticks(rotation=45)
plt.show()
"""))

cells.append(nbf.v4.new_code_cell("""# Q4: Are there any anomalies in gravitational force readings?
# We cleaned the extreme outliers, let's look at the distribution of the cleaned data
plt.figure(figsize=(8, 5))
sns.histplot(df['Gravitational_Force_N'], bins=30, kde=True)
plt.title('Distribution of Cleaned Gravitational Force')
plt.show()
"""))

cells.append(nbf.v4.new_code_cell("""# Q5: What time periods show peak research activity?
df['Month_Year'] = df['Timestamp'].dt.to_period('M')
monthly_activity = df.groupby('Month_Year').size()

plt.figure(figsize=(12, 5))
monthly_activity.plot(kind='line', marker='o')
plt.title('Research Activity Over Time (Experiments per Month)')
plt.ylabel('Number of Experiments')
plt.xlabel('Date')
plt.show()
"""))

cells.append(nbf.v4.new_code_cell("""# Q6: Pattern between temperature variance and experiment failure?
plt.figure(figsize=(10, 6))
sns.boxplot(x='Experiment_Status', y='Temperature_Variance_K', data=df)
plt.title('Temperature Variance vs. Experiment Status')
plt.show()
"""))

# PHASE 4: Hypothesis Testing
cells.append(nbf.v4.new_markdown_cell("""## PHASE 4 — Hypothesis Testing
Performing statistical tests:
- Pearson correlation
- Chi-square test
- T-test
- ANOVA"""))

cells.append(nbf.v4.new_code_cell("""# 1. Pearson correlation between magnetic flux and altitude
r, p_val = stats.pearsonr(df['Magnetic_Flux_Density_T'], df['Altitude_of_Levitation_m'])
print(f"Pearson Correlation (Magnetic Flux & Altitude): r={r:.4f}, p={p_val:.4e}")

# 2. Chi-square test for material type vs success/failure
contingency_table = pd.crosstab(df['Material_Type'], df['Experiment_Status'])
chi2, p, dof, expected = stats.chi2_contingency(contingency_table)
print(f"\\nChi-square Test (Material vs Status): chi2={chi2:.4f}, p={p:.4e}")

# 3. T-test comparing two lab locations' performance (Altitude)
lab_alpha = df[df['Lab_Location'] == 'Lab_Alpha_Houston']['Altitude_of_Levitation_m']
lab_beta = df[df['Lab_Location'] == 'Lab_Beta_Geneva']['Altitude_of_Levitation_m']

t_stat, t_pval = stats.ttest_ind(lab_alpha, lab_beta, equal_var=False)
print(f"\\nT-test (Alpha vs Beta Lab Altitude): t-statistic={t_stat:.4f}, p={t_pval:.4e}")

# 4. ANOVA test across multiple material types for altitude
model = ols('Altitude_of_Levitation_m ~ C(Material_Type)', data=df).fit()
anova_table = sm.stats.anova_lm(model, typ=2)
print("\\nANOVA Test (Altitude across Material Types):")
display(anova_table)
"""))

nb['cells'] = cells

with open('analysis.ipynb', 'w', encoding='utf-8') as f:
    nbf.write(nb, f)

print("analysis.ipynb successfully created.")
