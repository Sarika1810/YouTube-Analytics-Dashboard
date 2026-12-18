
# YouTube Analytics 2027
# Exploratory Data Analysis (EDA)

import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR / "Dataset" / "Cleaned" / "INvideos_cleaned.csv"
)

OUTPUT_DIR = BASE_DIR / "Dataset" / "Cleaned" / "EDA_Reports"


# Load cleaned dataset
def load_data():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            "Cleaned dataset not found. Run etl_pipeline.py first."
        )

    df = pd.read_csv(INPUT_FILE)

    df["trending_date"] = pd.to_datetime(
        df["trending_date"], errors="coerce"
    )

    print("Dataset loaded successfully!")

    return df


# Basic EDA
def perform_eda(df):

    print("\n========== DATASET INFORMATION ==========")

    print("Total Records:", len(df))
    print("Total Columns:", len(df.columns))

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Records:", df.duplicated().sum())

    print("\nNumeric Data Summary:")
    print(df.describe())


# Top performing videos
def top_videos(df):

    latest = df.sort_values("trending_date")

    latest = latest.drop_duplicates(
        subset=["video_id"], keep="last"
    )

    result = latest.nlargest(10, "views")

    return result[
        ["video_id", "title", "channel_title", "views", "likes"]
    ]


# Category analysis
def category_analysis(df):

    latest = df.sort_values("trending_date")

    latest = latest.drop_duplicates(
        subset=["video_id"], keep="last"
    )

    result = latest.groupby("category_id").agg(
        total_videos=("video_id", "nunique"),
        total_views=("views", "sum"),
        average_likes=("likes", "mean")
    ).reset_index()

    return result.sort_values(
        "total_views", ascending=False
    )


# Save analysis reports
def save_reports(df):

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    top_videos(df).to_csv(
        OUTPUT_DIR / "top_videos.csv", index=False
    )

    category_analysis(df).to_csv(
        OUTPUT_DIR / "category_analysis.csv", index=False
    )

    print("\nEDA reports saved successfully!")


# Main function
def main():

    df = load_data()

    perform_eda(df)

    save_reports(df)


if __name__ == "__main__":
    main()
