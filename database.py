
from pathlib import Path
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import CheckConstraint

# Create the SQLAlchemy database object
db = SQLAlchemy()

# Set the location of our SQLite database
BASE_DIR = Path(__file__).resolve().parent
DATABASE_DIR = BASE_DIR / "database"
DATABASE_PATH = DATABASE_DIR / "movies.db"


# Movie database model
class Movie(db.Model):

    __tablename__ = "movies"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    title = db.Column(db.String(200), nullable=False)
    genre = db.Column(db.String(100), nullable=True)
    director = db.Column(db.String(150), nullable=True)
    release_year = db.Column(db.Integer, nullable=True)
    rating = db.Column(db.Float, nullable=True)
    status = db.Column(
        db.String(30),
        nullable=False,
        default="Plan to Watch"
    )
    description = db.Column(db.Text, nullable=True)

    # Database validation rules
    __table_args__ = (
        CheckConstraint(
            "rating IS NULL OR (rating >= 0 AND rating <= 10)",
            name="check_movie_rating"
        ),
        CheckConstraint(
            "status IN ('Plan to Watch', 'Watching', 'Completed')",
            name="check_movie_status"
        ),
    )

    # Convert movie information into a dictionary
    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "genre": self.genre,
            "director": self.director,
            "release_year": self.release_year,
            "rating": self.rating,
            "status": self.status,
            "description": self.description
        }


# Initialize the database with our Flask application
def init_db(app):
    if "SQLALCHEMY_DATABASE_URI" not in app.config:
        DATABASE_DIR.mkdir(parents=True, exist_ok=True)
        app.config["SQLALCHEMY_DATABASE_URI"] = (
            f"sqlite:///{DATABASE_PATH.as_posix()}"
        )

    app.config["SQLALCHEMY_TRACK_MODIFIC    deactivateATIONS"] = False

    db.init_app(app)

    with app.app_context():
        db.create_all()
