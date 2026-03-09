import requests
import pandas as pd

def fetch_books():
    url = "https://openlibrary.org/subjects/fiction.json?limit=10"
    try:
        # Add a timeout and raise errors for bad HTTP responses
        response = requests.get(url, timeout=10)
        response.raise_for_status()  
        data = response.json()

        books = []
        for book in data.get("works", []):
            books.append({
                "title": book.get("title"),
                "author": book["authors"][0]["name"] if book.get("authors") else None,
                "year": book.get("first_publish_year")
            })

        df = pd.DataFrame(books)
        return df

    except requests.exceptions.RequestException as e:
        print(f"Error fetching books: {e}")
        # Return empty DataFrame so the rest of your pipeline can still run
        return pd.DataFrame(columns=["title", "author", "year"])

if __name__ == "__main__":
    df = fetch_books()
    print(df)