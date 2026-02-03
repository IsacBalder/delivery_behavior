import pandas as pd

# Loads the raw dataset from disk and returns it as a DataFrame.
# This function is responsible only for reading data, not for cleaning or transforming it.
def load_dataset(file_path: str) -> pd.DataFrame:
    print("trying to load dataset...")
    df = pd.read_csv(file_path)
    print("dataset loaded successfully")
    return df
