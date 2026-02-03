import pandas as pd

# Converts date and time-related columns to proper datetime/timedelta types.
# Invalid values are coerced to NaT to be handled later in the pipeline.
def convert_types(df: pd.DataFrame) -> pd.DataFrame:
    df['order_date'] = pd.to_datetime(df['order_date'])
    df['order_time'] = pd.to_timedelta(df['order_time'], errors='coerce')
    df['pickup_time'] = pd.to_timedelta(df['pickup_time'], errors='coerce')
    return df


# Converts selected object columns to categorical data types.
# This improves memory usage and prepares the data for analysis.
def convert_to_categories(df: pd.DataFrame) -> pd.DataFrame:
    cols = ['weather', 'traffic', 'vehicle', 'area', 'category']
    for col in cols:
        df[col] = df[col].astype('category')
    return df


# Handles missing values using different strategies depending on the column:
# - Adds an 'unknown' category for missing categorical values
# - Uses statistical imputation for numeric fields
# - Removes rows with critical missing geographic or time information
def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df['weather'] = df['weather'].cat.add_categories('unknown')
    df['weather'] = df['weather'].fillna('unknown')

    df['agent_age'] = df['agent_age'].fillna(df['agent_age'].median())
    df['agent_rating'] = df['agent_rating'].fillna(df['agent_rating'].mean())

    df = df.dropna(subset=['delivery_time', 'order_time', 'pickup_time'])
    df = df.dropna(subset=[
        'store_latitude', 'store_longitude',
        'drop_latitude', 'drop_longitude'
    ])

    return df
