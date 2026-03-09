import pandas as pd
from extract_books import fetch_books

def transform_data():

    df = fetch_books()

    # remove rows with missing values
    df = df.dropna()

    # convert year column to integer
    df["year"] = df["year"].astype(int)

    # clean author names
    df["author"] = df["author"].str.strip()

    # remove duplicates
    df = df.drop_duplicates()

    return df



if __name__ == "__main__":
    df = transform_data()
    print(df)