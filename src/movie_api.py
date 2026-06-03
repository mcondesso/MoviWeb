import requests
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
api_key = os.getenv("OMDB_API_KEY")
if not api_key:
    print("Error: OMDB_API_KEY not found in .env file.")
    raise RuntimeError("OMDB_API_KEY not found in .env file.")


def fetch_movie_details(movie_title: str) -> dict:
    """
    Fetches movie details (Year, Director, and Poster URL) from OMDB API.

    Args:
        movie_title (str): Title of the movie.

    Returns:
        dict: Dictionary containing Year, Director, and Poster URL.
              Returns None if the request fails.
    """

    base_url = "http://www.omdbapi.com/"
    params = {
        "t": movie_title,
        "apikey": api_key,
    }

    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()  # Raises an error for bad status codes
        data = response.json()

        if data.get("Response") == "False":
            raise requests.exceptions.RequestException(data.get("Error"))

        movie_details = {
            "title": data.get("Title"),
            "year": data.get("Year"),
            "director": data.get("Director"),
            "cover_url": data.get("Poster"),
        }
        print(f"Fetched details for '{movie_title}': {movie_details}")

    except requests.exceptions.RequestException as error:
        print(f"Request failed: {error}")

    return movie_details
