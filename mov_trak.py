"""
GOAL 1

- user search movies
- user add movie/save to local 
- user can view the saved

Data layer: Trakt API, saved movies, ratings, movie details
Logic layer: add movie, mark watched, calculate stats

First make search_movies(query)
Then make save_movie(movie)
Then make mark_watched(movie_id)

movie-tracker
→ search movie
→ add to watchlist
→ view watchlist
→ mark watched
→ rate movie
→ view watched history

Search movie → add to watchlist → mark watched → rate → view dashboard.

Version 1:
- Search movie from Trakt
- Show movie results in Streamlit
- Add selected movie to watchlist
- Store watchlist locally
- Display watchlist

Version 2:
- Mark movie as watched
- Add personal rating
- Add watched date
- Separate Watchlist and Watched pages

Version 3:
- Stats dashboard
- Favorite genres
- Highest-rated movies
- Recently watched list

"""



from trakt import Trakt
import logging


# Enable DEBUG Logging
logging.basicConfig(level=logging.DEBUG)

# Setup client defaults
Trakt.configuration.defaults.client(
    id='mock-client_id',
    secret='mock-client_secret'
)

def mov_search():
    pass

def mov_add():
    pass

def view_saved():
    pass



import json
import os
from pathlib import Path

import requests
from dotenv import load_dotenv


DATA_FILE = Path("movies.json")
TRAKT_SEARCH_URL = "https://api.trakt.tv/search/movie"


def get_trakt_headers():
    load_dotenv()

    client_id = os.getenv("TRAKT_CLIENT_ID")

    if not client_id:
        raise RuntimeError("TRAKT_CLIENT_ID missing. Add it to your .env file.")

    return {
        "Content-Type": "application/json",
        "trakt-api-key": client_id,
        "trakt-api-version": "2",
    }


def load_movies():
    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_movies(movies):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(movies, file, indent=4)


def clean_movie_data(movie):
    return {
        "trakt_id": movie["ids"]["trakt"],
        "title": movie.get("title"),
        "year": movie.get("year"),
        "overview": movie.get("overview"),
        "trakt_rating": movie.get("rating"),
        "status": "watchlist",
        "personal_rating": None,
    }


def mov_search(query):
    headers = get_trakt_headers()

    params = {
        "query": query,
        "extended": "full",
        "limit": 5,
    }

    response = requests.get(
        TRAKT_SEARCH_URL,
        headers=headers,
        params=params,
        timeout=10,
    )

    response.raise_for_status()

    results = response.json()

    movies = []

    for item in results:
        movie = item["movie"]
        movies.append(clean_movie_data(movie))

    return movies


def mov_add(movie):
    saved_movies = load_movies()

    for saved_movie in saved_movies:
        if saved_movie["trakt_id"] == movie["trakt_id"]:
            print("Movie already saved.")
            return

    saved_movies.append(movie)
    save_movies(saved_movies)

    print(f"Saved: {movie['title']} ({movie['year']})")


def view_saved():
    saved_movies = load_movies()

    if not saved_movies:
        print("No saved movies yet.")
        return

    print("\nSaved Movies")
    print("------------")

    for index, movie in enumerate(saved_movies, start=1):
        print(f"{index}. {movie['title']} ({movie['year']}) - {movie['status']}")


def search_and_add_movie():
    query = input("Search movie: ").strip()

    if not query:
        print("Search cannot be empty.")
        return

    movies = mov_search(query)

    if not movies:
        print("No movies found.")
        return

    print("\nSearch Results")
    print("--------------")

    for index, movie in enumerate(movies, start=1):
        print(f"{index}. {movie['title']} ({movie['year']})")

    choice = input("\nChoose movie number to save, or press Enter to cancel: ").strip()

    if not choice:
        print("Cancelled.")
        return

    if not choice.isdigit():
        print("Please enter a valid number.")
        return

    choice = int(choice)

    if choice < 1 or choice > len(movies):
        print("Invalid choice.")
        return

    selected_movie = movies[choice - 1]
    mov_add(selected_movie)


def main():
    while True:
        print("\nMovie Tracker")
        print("-------------")
        print("1. Search and add movie")
        print("2. View saved movies")
        print("3. Exit")

        choice = input("Choose: ").strip()

        if choice == "1":
            search_and_add_movie()
        elif choice == "2":
            view_saved()
        elif choice == "3":
            print("Bye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()