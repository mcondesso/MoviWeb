from src.models import db, User, Movie


class DataManager:
    # User operations
    def get_users(self):
        """Return all users."""
        return User.query.all()

    def create_user(self, name):
        """Create a new user and persist it."""
        new_user = User(name=name)
        db.session.add(new_user)
        db.session.commit()
        return new_user

    def get_user(self, user_id):
        """Return a user by primary key, or None if not found."""
        return User.query.get(user_id)

    def update_user(self, user_id, name):
        """Update a user's name and commit the change."""
        user = User.query.get(user_id)
        if user:
            user.name = name
            db.session.commit()
        return user

    def delete_user(self, user_id):
        """Delete a user by id. Returns True if deleted, False if not found."""
        user = User.query.get(user_id)
        if user:
            db.session.delete(user)
            db.session.commit()
            return True
        return False

    # Movie operations
    def get_movies_by_user_id(self, user_id):
        """Return all movies for a specific user."""
        return Movie.query.filter_by(user_id=user_id).all()

    def create_movie(self, title, year, director, cover_url, user_id):
        """Create a new movie and assign it to an existing user.

        The movie is persisted with a foreign-key reference to the user.
        """
        user = User.query.get(user_id)
        if user is None:
            return None

        new_movie = Movie(
            title=title,
            year=year,
            director=director,
            cover_url=cover_url,
            user=user,
        )
        db.session.add(new_movie)
        db.session.commit()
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
                movie.title = title
            if year is not None:
                movie.year = year
            if director is not None:
                movie.director = director
            if cover_url is not None:
                movie.cover_url = cover_url
            db.session.commit()
        return movie

    def delete_movie(self, movie_id):
        """Delete a movie and remove it from its user's movie list."""
        movie = Movie.query.get(movie_id)
        if movie:
            if movie.user is not None and movie in movie.user.movies:
                movie.user.movies.remove(movie)
            db.session.delete(movie)
            db.session.commit()
            return True
        return False
