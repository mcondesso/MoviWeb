import os

from flask import Flask

from src.data_manager import DataManager
from src.models import db

app = Flask(__name__)

library_db_path = os.path.join(
    os.path.abspath(os.path.dirname(__file__)), "data/movies.db"
)
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{library_db_path}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

data_manager = DataManager()  # Create an object of your DataManager class

if __name__ == "__main__":
    # with app.app_context():
    #     db.create_all()
    app.run(host="0.0.0.0", port=5000, debug=True)
