from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


movie_user = db.Table(
    "movie_user",
    db.Column("user_id", db.Integer, db.ForeignKey("user.id"), primary_key=True),
    db.Column("movie_id", db.Integer, db.ForeignKey("movie.id"), primary_key=True),
)


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    movies = db.relationship(
        "Movie",
        secondary=movie_user,
        back_populates="users",
    )


class Movie(db.Model):
    __tablename__ = "movies"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    year = db.Column(db.Integer, nullable=True)
    director = db.Column(db.String(200), nullable=True)
    cover_url = db.Column(db.String(255), nullable=True)
    users = db.relationship(
        "User",
        secondary=movie_user,
        back_populates="movies",
    )
