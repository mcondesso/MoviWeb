import os

from flask import Flask

from src.models import db

app = Flask(__name__)

library_db_path = os.path.join(
    os.path.abspath(os.path.dirname(__file__)), "data/library.sqlite"
)
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{library_db_path}"
db.init_app(app)

if __name__ == "__main__":
    # with app.app_context():
    #     db.create_all()
    app.run(host="0.0.0.0", port=5000, debug=True)
