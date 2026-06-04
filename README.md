# CodeAlpha_Analysis-of-Anti-Gravity-Electromagnetic-Levitation-Research-Data
# Anti-Gravity Technology Analysis

## Project Overview
This repository contains the full data analysis pipeline for the Anti-Gravity & Electromagnetic Levitation Research project. As a senior data scientist, the objective was to simulate, clean, explore, and analyze experimental data containing gravitational forces, magnetic flux, power consumption, and material types to extract meaningful insights.

## Project Structure
- `data_generator.py`: Generates the realistic synthetic dataset mimicking 1,000 levitation experiments.
- `raw_antigravity_data.csv`: The uncleaned generated dataset containing missing values, outliers, and type errors to simulate real-world data collection.
- `create_notebook.py`: Script to programmatically generate the Jupyter Notebook `analysis.ipynb`.
- `analysis.ipynb`: The core Jupyter Notebook containing all data cleaning, exploration, and hypothesis testing steps.
- `cleaned_antigravity_data.csv`: The final, high-quality dataset output from the Jupyter Notebook after cleaning and standardization.
- `generate_report.py`: Script using `fpdf` to construct the final findings report.
- `findings_report.pdf`: The final PDF report containing the top 5 key findings, data quality issues, recommendations, and surprising patterns.

## Analysis Phases
1. **Phase 1: Data Understanding**: Loading the dataset and analyzing shapes, data types, and base statistics.
2. **Phase 2: Data Cleaning**: Handling missing values, deduplication, datetime parsing, and IQR outlier removal.
3. **Phase 3: Deep Exploration**: Answering analytical questions using visualizations (seaborn/matplotlib) to find correlations and success metrics.
4. **Phase 4: Hypothesis Testing**: Pearson correlations, Chi-square tests for categorical variables, T-tests, and ANOVA for multi-group comparisons.
5. **Phase 5: Insights Report**: Synthesizing the data into a professional PDF summary.

## How to Run

1. **Activate the Virtual Environment**:
   (Assuming Windows PowerShell)
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

2. **Generate the Raw Data**:
   ```powershell
   python data_generator.py
   ```

3. **Generate the Jupyter Notebook**:
   ```powershell
   python create_notebook.py
   ```

4. **Execute the Analysis Notebook**:
   You can either open `analysis.ipynb` in Jupyter or run it automatically from the command line:
   ```powershell
   jupyter nbconvert --to notebook --execute --inplace analysis.ipynb
   ```
   *This will generate the `cleaned_antigravity_data.csv`.*

5. **Generate the PDF Report**:
   ```powershell
   python generate_report.py
   ```

## Prerequisites
- Python 3.8+
- Pandas
- Numpy
- Matplotlib
- Seaborn
- Scipy
- Statsmodels
- Jupyter
- nbformat
- fpdf2
