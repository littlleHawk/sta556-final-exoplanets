""" Utility functions for exoplanets report (`reports/final_report.qmd`)"""

import pandas as pd
import numpy as np

SEED = 42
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
def median_permutation_test(label_a_series:pd.Series, 
                            label_b_series:pd.Series, 
                            n_perm:int, seed = SEED):
    # initialize the random number generator using the seed
    rng = np.random.default_rng(seed)

    # create return object
    null_distribution = np.empty(n_perm)

    a = np.asarray(label_a_series)
    b = np.asarray(label_b_series)

    # get length of pool label a to split data later
    split_idx = len(a)
    
    # concatenate data
    combined = np.concatenate((a, b))
    # Permute (shuffle)
    for i in range(n_perm):
        permuted = rng.permutation(combined)
        null_distribution[i] = (np.median(permuted[:split_idx]) - 
                                np.median(permuted[split_idx:]))
    return null_distribution

def mc_pval(null_distribution, observed:float)->float:
    n_perm = len(null_distribution)
    return(1+ np.sum(
        np.abs(null_distribution)
        >= np.abs(observed)
    )) / (n_perm + 1)

def bootstrap_median_diff(data_series_a:pd.Series,
                        data_series_b:pd.Series,
                        n_boot:int, seed = SEED):
    rng = np.random.default_rng(seed)

    # Ceate return object
    sample_dist = np.empty(n_boot)
    
    data_array_a = np.asarray(data_series_a)
    data_array_b = np.asarray(data_series_b)

    for i in range(n_boot):
        sample_a = rng.choice(
            data_array_a,
            size=len(data_array_a),
            replace=True
        )

        sample_b = rng.choice(
            data_array_b,
            size=len(data_array_b),
            replace=True
        )

        sample_dist[i] = np.median(sample_a) - np.median(sample_b)

    return(sample_dist)