import os
import re

import requests
from dotenv import load_dotenv

# Load environment variables from .env file.
load_dotenv()
api_key = os.getenv("OMDB_API_KEY")


def _normalize_value(value):
    if value is None:
        return None
    value_text = str(value).strip()
    if value_text == "" or value_text.upper() == "N/A":
        return None
    return value_text


def _parse_year(year_text):
    value = _normalize_value(year_text)
    if value is None:
        return None

    match = re.search(r"\d{4}", value)
    if match:
        try:
            return int(match.group())
        except ValueError:
            return None
    return None


def fetch_movie_details(movie_title: str) -> dict | None:
    """Fetch movie details from the OMDB API and normalize the response."""
    if not api_key:
        raise RuntimeError("OMDB_API_KEY is not configured.")

    if not movie_title or not movie_title.strip():
        return None

    base_url = "http://www.omdbapi.com/"
    params = {
        "t": movie_title.strip(),
        "apikey": api_key,
    }

    try:
        response = requests.get(base_url, params=params, timeout=5)
        response.raise_for_status()
        data = response.json()

        if data.get("Response") == "False":
            return None

        movie_details = {
            "title": _normalize_value(data.get("Title")),
            "year": _parse_year(data.get("Year")),
            "director": _normalize_value(data.get("Director")),
            "cover_url": _normalize_value(data.get("Poster")),
        }

        if movie_details["title"] is None:
            return None

        return movie_details

    except requests.exceptions.RequestException as error:
        print(f"Request failed for '{movie_title}': {error}")
        return None
    except ValueError as error:
        print(f"Failed to parse OMDB response for '{movie_title}': {error}")
        return None
