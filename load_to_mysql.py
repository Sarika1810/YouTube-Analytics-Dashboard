
# YouTube Analytics 2027
# Load Cleaned CSV Data into MySQL

import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text, URL

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR / "Dataset" / "Cleaned" / "INvideos_cleaned.csv"
)

# MySQL connection details
DB_USER = "yt_analytics"
DB_PASSWORD = "YT_Project@2027"
DB_HOST = "localhost"
DB_PORT = 3306
DB_NAME = "youtube_analytics_2027"


# STEP 1: Connect to MySQL
def connect_mysql():

    connection_url = URL.create(
        "mysql+pymysql",
        username=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME
    )

    engine = create_engine(connection_url)

    with engine.connect() as connection:
        print("MySQL connected successfully!")

    return engine


# STEP 2: Load cleaned CSV
def load_csv():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Cleaned CSV not found: {INPUT_FILE}. Run ETL first."
        )

    df = pd.read_csv(INPUT_FILE, low_memory=False)

    # Convert dates
    df["trending_date"] = pd.to_datetime(
        df["trending_date"], errors="coerce"
    )

    df["publish_time"] = pd.to_datetime(
        df["publish_time"], errors="coerce", utc=True
    ).dt.tz_convert(None)

    return df


# STEP 3: Insert data into MySQL
def load_to_mysql(engine, df):

    with engine.begin() as connection:

        count = connection.execute(
            text("SELECT COUNT(*) FROM videos")
        ).scalar()

        if count > 0:
            raise RuntimeError(
                "Videos table already contains data. "
                "Clear it before loading again."
            )

    df.to_sql(
        name="videos",
        con=engine,
        if_exists="append",
        index=False,
        chunksize=500
    )

    print("\nData loaded into MySQL successfully!")


# STEP 4: Verify records
def verify_data(engine):

    with engine.connect() as connection:

        count = connection.execute(
            text("SELECT COUNT(*) FROM videos")
        ).scalar()

        print("\nTotal records in MySQL:", count)


# MAIN FUNCTION
def main():

    engine = connect_mysql()

    df = load_csv()

    print("CSV loaded successfully!")
    print("CSV records:", len(df))

    load_to_mysql(engine, df)

    verify_data(engine)

    engine.dispose()


if __name__ == "__main__":
    main()

