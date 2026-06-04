import os
import secrets

from flask import (
    Flask,
    abort,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

from src.data_manager import DataManager
from src.models import db
from src.movie_api import fetch_movie_details

app = Flask(__name__)

library_db_path = os.path.join(
    os.path.abspath(os.path.dirname(__file__)), "data/movies.db"
)
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{library_db_path}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-key-change-me")

db.init_app(app)


def _get_csrf_token():
    token = session.get("csrf_token")
    if not token:
        token = secrets.token_hex(16)
        session["csrf_token"] = token
    return token


@app.context_processor
def inject_csrf_token():
    return {"csrf_token": _get_csrf_token()}


data_manager = DataManager()


def _validate_csrf_token():
    token = request.form.get("csrf_token")
    if not token or token != session.get("csrf_token"):
        abort(400)


def _get_user_or_404(user_id):
    user = data_manager.get_user(user_id)
    if user is None:
        abort(404)
    return user


def _get_movie_or_404(movie_id, user_id=None):
    movie = data_manager.get_movie(movie_id)
    if movie is None or (user_id is not None and movie.user_id != user_id):
        abort(404)
    return movie


@app.route("/")
def index():
    users = data_manager.get_users()
    return render_template("index.html", users=users)


@app.route("/users", methods=["POST"])
def create_user():
    _validate_csrf_token()
    name = request.form.get("name", "").strip()
    if not name:
        flash("Please enter a user name.", "warning")
        return redirect(url_for("index"))

    user = data_manager.create_user(name)
    if user is None:
        flash("Could not create user. Please try again.", "danger")
    else:
        flash(f"User '{user.name}' was created.", "success")
    return redirect(url_for("index"))


@app.route("/users/<int:user_id>/movies", methods=["GET"])
def user_movies(user_id):
    user = _get_user_or_404(user_id)
    movies = data_manager.get_movies_by_user_id(user_id)
    return render_template("movies.html", user=user, movies=movies)


@app.route("/users/<int:user_id>/movies", methods=["POST"])
def add_movie(user_id):
    _validate_csrf_token()
    _get_user_or_404(user_id)
    title = request.form.get("title", "").strip()

    if not title:
        flash("Please enter a movie title.", "warning")
        return redirect(url_for("user_movies", user_id=user_id))

    try:
        movie_data = fetch_movie_details(title)
    except RuntimeError as error:
        flash(str(error), "danger")
        return redirect(url_for("user_movies", user_id=user_id))

    if not movie_data:
        flash(
            "Movie not found or OMDB request failed. Try a different title.",
            "danger",
        )
        return redirect(url_for("user_movies", user_id=user_id))

    movie = data_manager.create_movie(
        title=movie_data.get("title"),
        year=movie_data.get("year"),
        director=movie_data.get("director"),
        cover_url=movie_data.get("cover_url"),
        user_id=user_id,
    )

    if movie is None:
        flash("Could not save movie. Please try again.", "danger")
    else:
        flash(f"Added movie '{movie.title}'.", "success")

    return redirect(url_for("user_movies", user_id=user_id))


@app.route("/users/<int:user_id>/movies/<int:movie_id>/update", methods=["POST"])
def update_movie(user_id, movie_id):
    _validate_csrf_token()
    _get_user_or_404(user_id)
    _get_movie_or_404(movie_id, user_id=user_id)
    title = request.form.get("title", "").strip()

    if not title:
        flash("Movie title cannot be empty.", "warning")
    else:
        data_manager.update_movie(movie_id, title=title)
        flash(f"Updated movie to '{title}'.", "success")

    return redirect(url_for("user_movies", user_id=user_id))


@app.route("/users/<int:user_id>/movies/<int:movie_id>/delete", methods=["POST"])
def delete_movie(user_id, movie_id):
    _validate_csrf_token()
    _get_user_or_404(user_id)
    movie = _get_movie_or_404(movie_id, user_id=user_id)
    data_manager.delete_movie(movie_id)
    flash(f"Deleted movie '{movie.title}'.", "success")
    return redirect(url_for("user_movies", user_id=user_id))


@app.errorhandler(400)
def bad_request(e):
    return render_template("400.html"), 400


@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


@app.errorhandler(500)
def internal_server_error(e):
    return render_template("500.html"), 500


if __name__ == "__main__":
    # with app.app_context():
    #     db.create_all()
    app.run(host="0.0.0.0", port=5000, debug=True)
