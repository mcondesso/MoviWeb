from sqlalchemy.exc import SQLAlchemyError

from src.models import db, Movie, User


class DataManager:
    def _commit(self):
        try:
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            raise

    # User operations
    def get_users(self):
        """Return all users."""
        return User.query.all()

    def create_user(self, name):
        """Create a new user and persist it."""
        name = name.strip() if name else None
        if not name:
            return None

        new_user = User(name=name)
        db.session.add(new_user)
        self._commit()
        return new_user

    def get_user(self, user_id):
        """Return a user by primary key, or None if not found."""
        return User.query.get(user_id)

    def update_user(self, user_id, name):
        """Update a user's name and commit the change."""
        user = User.query.get(user_id)
        if user and name:
            name = name.strip()
            if name:
                user.name = name
                self._commit()
        return user

    def delete_user(self, user_id):
        """Delete a user by id. Returns True if deleted, False if not found."""
        user = User.query.get(user_id)
        if user:
            db.session.delete(user)
            self._commit()
            return True
        return False

    # Movie operations
    def get_movies_by_user_id(self, user_id):
        """Return all movies for a specific user."""
        return Movie.query.filter_by(user_id=user_id).all()

    def create_movie(self, title, year, director, cover_url, user_id):
        """Create a new movie and assign it to an existing user."""
        title = title.strip() if title else None
        if not title:
            return None

        user = User.query.get(user_id)
        if user is None:
            return None

        new_movie = Movie(
            title=title,
            year=year,
            director=director.strip() if director else None,
            cover_url=cover_url.strip() if cover_url else None,
            user=user,
        )
        db.session.add(new_movie)
        self._commit()
        return new_movie

    def get_movie(self, movie_id):
        """Return a movie by primary key, or None if not found."""
        return Movie.query.get(movie_id)

    def update_movie(
        self, movie_id, title=None, year=None, director=None, cover_url=None
    ):
        """Update movie properties and commit the change."""
        movie = Movie.query.get(movie_id)
        if movie:
            if title is not None:
                new_title = title.strip()
                if new_title:
                    movie.title = new_title
            if year is not None:
                movie.year = year
            if director is not None:
                movie.director = director.strip() or None
            if cover_url is not None:
                movie.cover_url = cover_url.strip() or None
            self._commit()
        return movie

    def delete_movie(self, movie_id):
        """Delete a movie from its user's list."""
        movie = Movie.query.get(movie_id)
        if movie:
            db.session.delete(movie)
            self._commit()
            return True
        return False
