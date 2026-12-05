
import pytest

from app import create_app
from database import db


# Create a separate application and temporary database for each test.
@pytest.fixture
def client(tmp_path):
    test_database = tmp_path / "test_movies.db"

    test_app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": (
            f"sqlite:///{test_database.as_posix()}"
        )
    })

    with test_app.app_context():
        db.drop_all()
        db.create_all()

        yield test_app.test_client()

        db.session.remove()
        db.drop_all()


# Sample movie data used by the tests.
def sample_movie():
    return {
        "title": "Interstellar",
        "genre": "Sci-Fi",
        "director": "Christopher Nolan",
        "release_year": 2014,
        "rating": 9.5,
        "status": "Completed",
        "description": "A team of explorers travels through a wormhole."
    }


# TEST 1: Create a movie.
def test_create_movie(client):
    response = client.post(
        "/api/v1/movies",
        json=sample_movie()
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["movie"]["title"] == "Interstellar"
    assert data["movie"]["genre"] == "Sci-Fi"
    assert data["movie"]["id"] is not None


# TEST 2: Retrieve all movies.
def test_get_all_movies(client):
    client.post(
        "/api/v1/movies",
        json=sample_movie()
    )

    response = client.get("/api/v1/movies")

    assert response.status_code == 200

    data = response.get_json()

    assert data["count"] == 1
    assert len(data["movies"]) == 1
    assert data["movies"][0]["title"] == "Interstellar"


# TEST 3: Retrieve a movie by ID.
def test_get_movie_by_id(client):
    create_response = client.post(
        "/api/v1/movies",
        json=sample_movie()
    )

    movie_id = create_response.get_json()["movie"]["id"]

    response = client.get(f"/api/v1/movies/{movie_id}")

    assert response.status_code == 200

    data = response.get_json()

    assert data["movie"]["id"] == movie_id
    assert data["movie"]["title"] == "Interstellar"


# TEST 4: Update a movie.
def test_update_movie(client):
    create_response = client.post(
        "/api/v1/movies",
        json=sample_movie()
    )

    movie_id = create_response.get_json()["movie"]["id"]

    updated_movie = sample_movie()
    updated_movie["title"] = "Interstellar Updated"
    updated_movie["rating"] = 10

    response = client.put(
        f"/api/v1/movies/{movie_id}",
        json=updated_movie
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["movie"]["title"] == "Interstellar Updated"
    assert data["movie"]["rating"] == 10


# TEST 5: Delete a movie.
def test_delete_movie(client):
    create_response = client.post(
        "/api/v1/movies",
        json=sample_movie()
    )

    movie_id = create_response.get_json()["movie"]["id"]

    response = client.delete(
        f"/api/v1/movies/{movie_id}"
    )

    assert response.status_code == 200

    # Verify that the movie no longer exists.
    get_response = client.get(
        f"/api/v1/movies/{movie_id}"
    )

    assert get_response.status_code == 404
