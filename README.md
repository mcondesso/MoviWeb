# Movie Library

A simple Flask movie collection application for managing users and their favorite movies using SQLite storage and web forms.

## Features

- **Add users** – Create new users by name
- **View user movies** – Click a user to view their favorite movie list
- **Add movies** – Add movies using title and optional year
- **Update movie titles** – Edit a movie title directly from the movie list
- **Delete movies** – Remove movies from a user's collection
- **Error pages** – Custom HTML pages for 404 and 500 errors
- **Flask templates** – Render pages with Jinja2 templates

## Setup

1. Clone the repository
2. Create and activate a Python virtual environment
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file with your OMDB API key:
   ```bash
   OMDB_API_KEY=your_api_key_here
   SECRET_KEY=a-secure-random-secret
   ```

## Usage

Run the application:
```bash
python app.py
```

Open your browser at `http://127.0.0.1:5000` and use the site to:
- Add new users
- Browse each user's movies
- Add and delete movies
- Update movie titles directly from the movie list

The SQLite database file is prepopulated with some example users and movies.
