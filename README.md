# Task 5 – Titanic Exploratory Data Analysis (EDA)

## Objective
Explore the Titanic passenger dataset using descriptive statistics and visualizations to identify patterns, relationships, missing values and potential outliers.

## Dataset
- `data/titanic.csv` – 891 rows × 12 columns
- Target: `Survived` (0 = did not survive, 1 = survived)
- Public source: https://github.com/datasciencedojo/datasets/blob/master/titanic.csv

## Tools
Python, Pandas, NumPy, Matplotlib, Seaborn and Jupyter Notebook.

## Deliverables
- `notebooks/Titanic_EDA_Task5.ipynb` – complete notebook with executed outputs
- `reports/Titanic_EDA_Findings_Report.pdf` – findings report
- `data/titanic.csv` – raw dataset
- `data/titanic_eda_analysis_copy.csv` – analysis copy
- `visualizations/` – exported charts
- `src/run_eda.py` – quick data summary
- `requirements.txt`

## Run the project
1. Install Python 3.
2. Open terminal in this project folder.
3. Run `pip install -r requirements.txt`.
4. Run `jupyter notebook`.
5. Open `notebooks/Titanic_EDA_Task5.ipynb` and choose Run All.

Keep the folder structure unchanged. The notebook reads `data/titanic.csv`.

## Analysis included
`.info()`, `.describe()`, `.value_counts()`, missing-value analysis, histograms, boxplots, scatterplots, pairplot, correlation heatmap, univariate, bivariate and multivariate analysis, observations and conclusion.

## Data quality decisions
The raw data is preserved. A separate analysis copy uses median imputation for Age and mode imputation for Embarked. Cabin is not imputed because most values are missing.
