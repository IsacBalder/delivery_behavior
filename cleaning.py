import pandas as pd

# Standardizes column names to lowercase to ensure consistency
# across the pipeline and avoid case-related issues.
def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = df.columns.str.lower()
    return df


# Normalizes categorical text values by converting them to lowercase.
# This prevents duplicated categories caused by different text casing.
def lowercase_categoricals(df: pd.DataFrame) -> pd.DataFrame:
    cols = ['weather', 'traffic', 'vehicle', 'area', 'category']
    for col in cols:
        df[col] = df[col].str.lower()
    return df
