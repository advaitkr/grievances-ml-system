import pandas as pd

from src.preprocessing.preprocess_pipeline import (
    preprocess
)


def process_dataset():

    df = pd.read_csv(
        "data/raw/grievances.csv"
    )

    df["clean_text"] = (
        df["complaint"]
        .astype(str)
        .apply(preprocess)
    )

    df.to_csv(
        "data/processed/grievances_processed.csv",
        index=False
    )

    print(
        f"Processed {len(df)} records successfully."
    )


if __name__ == "__main__":
    process_dataset()
