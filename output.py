# Saves the final cleaned dataset to disk.
# This module isolates output logic from data processing logic.
def save_dataset(df, output_path: str):
    df.to_csv(output_path, index=False)
    print("dataset saved successfully")
