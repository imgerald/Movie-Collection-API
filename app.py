# This file will be the main entry point of our API. It will receive requests, 
# communicate with the database, and return responses.



from pathlib import Path

from flask import (
    Flask,
    jsonify,
    request,
    send_from_directory
)

from flask_swagger_ui import get_swaggerui_blueprint

from database import db, Movie, init_db

ALLOWED_STATUSES = [
    "Plan to Watch",
    "Watching",
    "Completed"
]


def validate_movie_data(data):
    if not isinstance(data, dict):
        return None, "Request body must be a JSON object."

    title = data.get("title")

    if not isinstance(title, str) or not title.strip():
        return None, "Movie title is required."

    if len(title.strip()) > 200:
        return None, "Movie title must not exceed 200 characters."

    text_fields = {
        "genre": 100,
        "director": 150,
        "description": None
    }

    for field, max_length in text_fields.items():
        value = data.get(field)

        if value is not None and not isinstance(value, str):
            return None, f"{field} must be a string."

        if value is not None and max_length and len(value) > max_length:
            return None, f"{field} must not exceed {max_length} characters."

    release_year = data.get("release_year")

    if release_year is not None:
        if type(release_year) is not int:
            return None, "Release year must be an integer."

        if release_year < 1888 or release_year > 2100:
            return None, "Release year must be between 1888 and 2100."

    rating = data.get("rating")

    if rating is not None:
        if type(rating) not in (int, float):
            return None, "Rating must be a number."

        if not 0 <= rating <= 10:
            return None, "Rating must be between 0 and 10."

    status = data.get("status", "Plan to Watch")

    if status not in ALLOWED_STATUSES:
        return None, "Invalid movie status."

    movie_data = {
        "title": title.strip(),
        "genre": data.get("genre"),
        "director": data.get("director"),
        "release_year": release_year,
        "rating": rating,
        "status": status,
        "description": data.get("description")
    }

    return movie_data, None


def create_app(test_config=None):
    app = Flask(__name__)

    # Apply custom configuration before initializing the database.
    if test_config:
        app.config.update(test_config)

    init_db(app)

        # Swagger UI configuration
    swagger_blueprint = get_swaggerui_blueprint(
        "/apidocs",
        "/openapi.yaml",
        config={
            "app_name": "Movie Collection API"
        }
    )

    app.register_blueprint(
        swagger_blueprint,
        url_prefix="/apidocs"
    )

    
    
    # Serve the OpenAPI specification file
    @app.route("/openapi.yaml")
    def openapi_spec():
        documentation_folder = (
            Path(__file__).resolve().parent / "documentation"
        )

        return send_from_directory(
            str(documentation_folder),
            "openapi.yaml"
        )

    @app.route("/", methods=["GET"])
    def home():
        return jsonify({
            "message": "Welcome to Movie Collection API",
            "version": "1.0",
            "endpoints": "/api/v1/movies"
        }), 200

    @app.route("/health")
    def health():
        return {"status": "healthy"}, 200

    # GET all movies
    @app.route("/api/v1/movies", methods=["GET"])
    def get_movies():
        movies = Movie.query.order_by(Movie.id).all()

        return jsonify({
            "count": len(movies),
            "movies": [movie.to_dict() for movie in movies]
        }), 200

    # GET one movie by ID
    @app.route("/api/v1/movies/<int:movie_id>", methods=["GET"])
    def get_movie(movie_id):
        movie = db.session.get(Movie, movie_id)

        if movie is None:
            return jsonify({"error": "Movie not found."}), 404

        return jsonify({"movie": movie.to_dict()}), 200

    # CREATE a movie
    @app.route("/api/v1/movies", methods=["POST"])
    def create_movie():
        data = request.get_json(silent=True)

        if data is None:
            return jsonify({
                "error": "A valid JSON request body is required."
            }), 400

        movie_data, error = validate_movie_data(data)

        if error:
            return jsonify({"error": error}), 400

        movie = Movie(**movie_data)

        db.session.add(movie)
        db.session.commit()

        return jsonify({
            "message": "Movie created successfully.",
            "movie": movie.to_dict()
        }), 201

    # UPDATE a movie
    @app.route("/api/v1/movies/<int:movie_id>", methods=["PUT"])
    def update_movie(movie_id):
        movie = db.session.get(Movie, movie_id)

        if movie is None:
            return jsonify({"error": "Movie not found."}), 404

        data = request.get_json(silent=True)

        if data is None:
            return jsonify({
                "error": "A valid JSON request body is required."
            }), 400

        movie_data, error = validate_movie_data(data)

        if error:
            return jsonify({"error": error}), 400

        for field, value in movie_data.items():
            setattr(movie, field, value)

        db.session.commit()

        return jsonify({
            "message": "Movie updated successfully.",
            "movie": movie.to_dict()
        }), 200

    # DELETE a movie
    @app.route("/api/v1/movies/<int:movie_id>", methods=["DELETE"])
    def delete_movie(movie_id):
        movie = db.session.get(Movie, movie_id)

        if movie is None:
            return jsonify({"error": "Movie not found."}), 404

        db.session.delete(movie)
        db.session.commit()

        return jsonify({
            "message": "Movie deleted successfully."
        }), 200

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            "error": "The requested endpoint does not exist."
        }), 404

    @app.errorhandler(405)
    def method_not_allowed(error):
        return jsonify({
            "error": "The HTTP method is not allowed for this endpoint."
        }), 405

    return app

    
# Create the normal application when running app.py directly.
app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
