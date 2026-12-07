""" Utility functions for exoplanets report (`reports/final_report.qmd`)"""

import pandas as pd

# Cleaning and data assessment

def get_grouped_missingness(df:pd.DataFrame, group_col:str, select_cols:list[str]|None = None) -> pd.DataFrame:
    if select_cols is None:
        select_cols = list(df.drop(columns= [group_col]).columns)
    return df.groupby(group_col).apply(lambda group: group.isna().sum())[select_cols]

def create_summary_table(df: pd.DataFrame, precision:int = 3) -> pd.DataFrame:
    numeric_df = df.select_dtypes(include="number")

    summary = pd.DataFrame({
        "Column Name": numeric_df.columns,
        "Count" : numeric_df.count(),
        "Mean": numeric_df.mean().values.round(precision),
        "Std. Dev.": numeric_df.std().values.round(precision),
        "Max": numeric_df.max().values.round(precision),
        "Min": numeric_df.min().values.round(precision),
    })

    return summary

def standardize_data(df:pd.DataFrame) -> pd.DataFrame:
    std_df = df.copy(deep=True)
    for col in std_df.columns:
        if std_df[col].dtype == "float64":
            std_df[col] = (df[col] - df[col].mean())/df[col].std()
    return std_df

# Computational Methods
