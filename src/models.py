from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    movies = db.relationship("Movie", back_populates="user", lazy=True)

    def __repr__(self):
        return f"User({self.name})"

    def to_dict(self):
        """Return a serializable dict for this user."""
        data = {"id": self.id, "name": self.name}
        data["movies"] = [movie.to_dict() for movie in self.movies]
        return data


class Movie(db.Model):
    __tablename__ = "movies"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    year = db.Column(db.Integer, nullable=True)
    director = db.Column(db.String(200), nullable=True)
    cover_url = db.Column(db.String(255), nullable=True)

    # One-to-many: a movie belongs to a single user
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    user = db.relationship("User", back_populates="movies")

    def __repr__(self):
        return f"Movie({self.title}, {self.year})"

    def to_dict(self):
        """Return a serializable dict for this movie."""
        data = {
            "id": self.id,
            "title": self.title,
            "year": self.year,
            "director": self.director,
            "cover_url": self.cover_url,
            "user": self.user.name,
        }
        return data
