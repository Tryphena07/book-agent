import json
from pathlib import Path
import requests

class BookAgent:
    def __init__(self, data_path="data/books.json"):
        self.data_path = Path(data_path)
        self.books = self.load_books()

    def load_books(self):
        if not self.data_path.exists():
            return []

        with open(self.data_path,'r') as file:
            return json.load(file)

    def save_books(self):
        with open(self.data_path,'w') as file:
            json.dump(self.books, file,indent=2)

    def add_book(self,title,genre, author,rating,year, read=False):
        book ={
            "title": title,
            "genre": genre,
            "author": author,
            "rating": rating,
            "year": year,
            "read": read

        }
        self.books.append(book)
        self.save_books()

    def list_books(self):
        return self.books

    def search_by_genre(self,genre):
        return [
        book for book in self.books
        if book["genre"].lower() == genre.lower()
        ]

    def recommend (self,min_rating=8):
        return [
            book for book in self.books
            if book["rating"] >= min_rating

        ]

    def fetch_book_details(self,title):
        url = "https://www.googleapis.com/books/v1/volumes"
        params = {"q": title}

        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()

        data = response.json()
        if "items" not in data:
            return None

        info = data["items"][0]["volumeInfo"]

        return {
            "title": info.get("title", title),
            "author": ", ".join(info.get("authors", ["Unknown"])),
            "genre": (info.get("categories", ["Unknown"])[0]),
            "rating": info.get("averageRating", 7.0),
            "year": int(info.get("publishedDate", "2000")[:4]),
            "read": False,
        }

    # ---------- RUN / DEMO ----------


if __name__ == "__main__":
    agent = BookAgent()

    print("\n📚 Book Agent\n")

    book_name = input("Enter book title: ")
    book = agent.fetch_book_details(book_name)

    if book:
        print("\nBook found from API:")
        for k, v in book.items():
            print(f"{k}: {v}")

        agent.add_book(**book)
        print("\nBook saved to library.")
    else:
        print("\nBook not found.")

