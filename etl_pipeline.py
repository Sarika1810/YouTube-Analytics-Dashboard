
# YouTube Analytics 2027
# Python ETL Pipeline

import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "Dataset" / "Raw" / "Videos" / "INvideos.csv"

OUTPUT_FILE = BASE_DIR / "Dataset" / "Cleaned" / "INvideos_cleaned.csv"


# STEP 1: EXTRACT
def extract_data():

    df = pd.read_csv(INPUT_FILE, low_memory=False)

    print("Data extracted successfully!")
    print("Original Shape:", df.shape)

    return df


# STEP 2: TRANSFORM
def transform_data(df):

    df = df.copy()

    # Remove extra spaces from text columns
    text_columns = [
        "video_id", "title", "channel_title",
        "tags", "thumbnail_link", "description"
    ]

    for col in text_columns:
        df[col] = df[col].astype("string").str.strip()

    # Handle missing text in optional columns
    df["tags"] = df["tags"].fillna("")
    df["description"] = df["description"].fillna("")

    # Convert trending date: 17.14.11 -> 2017-11-14
    def convert_trending_date(value):
        try:
            year, day, month = map(int, str(value).split("."))
            return pd.Timestamp(
                year=2000 + year,
                month=month,
                day=day
            )
        except (ValueError, TypeError):
            return pd.NaT

    df["trending_date"] = df["trending_date"].apply(
        convert_trending_date
    )

    # Convert publish time
    df["publish_time"] = pd.to_datetime(
        df["publish_time"],
        errors="coerce",
        utc=True
    )

    # Convert numeric columns
    numeric_columns = [
        "category_id", "views", "likes",
        "dislikes", "comment_count"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        ).astype("Int64")

    # Convert Boolean columns
    boolean_columns = [
        "comments_disabled",
        "ratings_disabled",
        "video_error_or_removed"
    ]

    def convert_boolean(value):
        value = str(value).strip().lower()

        if value in ["true", "1", "yes"]:
            return True
        if value in ["false", "0", "no"]:
            return False

        return pd.NA

    for col in boolean_columns:
        df[col] = df[col].map(convert_boolean).astype("boolean")

    # Remove records without essential identifiers
    df = df.dropna(
        subset=["video_id", "trending_date"]
    )

    # Remove exact duplicate rows only
    before = len(df)
    df = df.drop_duplicates()
    duplicates_removed = before - len(df)

    # Flag negative numeric values as missing
    for col in ["views", "likes", "dislikes", "comment_count"]:
        df.loc[df[col] < 0, col] = pd.NA

    print("\nData transformation completed!")
    print("Exact duplicates removed:", duplicates_removed)
    print("Cleaned Shape:", df.shape)
    print("\nMissing Values:")
    print(df.isnull().sum())

    return df


# STEP 3: LOAD
def load_data(df):

    OUTPUT_FILE.parent.mkdir(
        parents=True, exist_ok=True
    )

    df.to_csv(OUTPUT_FILE, index=False)

    print("\nCleaned dataset saved successfully!")
    print("File:", OUTPUT_FILE)


# MAIN FUNCTION
def main():

    df = extract_data()

    cleaned_df = transform_data(df)

    load_data(cleaned_df)


if __name__ == "__main__":
    main()
