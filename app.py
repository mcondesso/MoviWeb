import os

from flask import Flask, render_template, request, redirect, url_for

from src.data_manager import DataManager
from src.models import db
from src.movie_api import fetch_movie_details

app = Flask(__name__)

library_db_path = os.path.join(
    os.path.abspath(os.path.dirname(__file__)), "data/movies.db"
)
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{library_db_path}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

data_manager = DataManager()  # Create an object of your DataManager class


@app.route("/")
def index():
    """Home page: show all users and add-user form."""
    users = data_manager.get_users()
    return render_template("index.html", users=users)


@app.route("/users", methods=["POST"])
def create_user():
    """Handle add-user form and redirect back to home."""
    name = request.form.get("name")
    if name:
        data_manager.create_user(name)
    return redirect(url_for("index"))


@app.route("/users/<int:user_id>/movies", methods=["GET"])
def user_movies(user_id):
    """Show a user's movies."""
    user = data_manager.get_user(user_id)
    if user is None:
        return redirect(url_for("index"))

    movies = data_manager.get_movies_by_user_id(user_id)

    return render_template("movies.html", user=user, movies=movies)


@app.route("/users/<int:user_id>/movies", methods=["POST"])
def add_movie(user_id):
    """Add a new movie for a user, then redirect back to the movies page."""
    title = request.form.get("title")

    if not title:
        return redirect(url_for("user_movies", user_id=user_id))

    data = fetch_movie_details(title)

    data_manager.create_movie(
        title=data.get("title"),
        year=data.get("year"),
        director=data.get("director"),
        cover_url=data.get("cover_url"),
        user_id=user_id,
    )

    return redirect(url_for("user_movies", user_id=user_id))


@app.route("/users/<int:user_id>/movies/<int:movie_id>/update", methods=["POST"])
def update_movie(user_id, movie_id):
    """Update a movie's title for a user, then redirect back."""
    title = request.form.get("title")
    if title:
        data_manager.update_movie(movie_id, title=title)
    return redirect(url_for("user_movies", user_id=user_id))


@app.route("/users/<int:user_id>/movies/<int:movie_id>/delete", methods=["POST"])
def delete_movie(user_id, movie_id):
    """Delete a movie from a user's list, then redirect back."""
    data_manager.delete_movie(movie_id)
    return redirect(url_for("user_movies", user_id=user_id))


# Error handling
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_server_error(e):
    return render_template('500.html'), 500


if __name__ == "__main__":
    # with app.app_context():
    # db.create_all()
    app.run(host="0.0.0.0", port=5000, debug=True)
