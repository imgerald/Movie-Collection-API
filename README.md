
# Movie Collection API

A RESTful API built with Python, Flask, and SQLite for managing a personal movie collection.

## 1. Project Overview

The Movie Collection API is a RESTful web service designed to help users organize and manage their personal movie collections. It allows users to add movies, view their collection, update movie information, and delete records when they are no longer needed.

Each movie contains information such as its title, genre, director, release year, rating, viewing status, and description. The API also allows users to track whether a movie is planned to be watched, currently being watched, or already completed.

The project demonstrates how RESTful API principles can be applied to a practical application using Python, Flask, and SQLite.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Backend web framework |
| Flask-SQLAlchemy | Database integration |
| SQLite | Stores movie records |
| Postman | API testing |
| Pytest | Automated testing |
| Swagger/OpenAPI | API documentation |

## 3. System Architecture

The application follows a simple three-layer architecture.

```mermaid
flowchart TD
    A["Client<br/>Postman / Browser"] -->|"HTTP Requests"| B["Flask API Server<br/>Movie Collection API"]
    B -->|"Database Operations"| C[("SQLite Database<br/>movies.db")]
    C -->|"Movie Records"| B
    B -->|"JSON Responses"| A
```

### Architecture Explanation

- **Client:** Sends HTTP requests to the API. Postman and a web browser can be used to interact with the application.
- **Flask API Server:** Receives requests, processes the data, validates input, and performs the requested CRUD operations.
- **SQLite Database:** Stores the movie records and provides the information requested by the API.

The API communicates with clients using HTTP requests and JSON responses.

## 4. Installation and Setup Instructions

Follow these steps to run the Movie Collection API locally.

### Prerequisites

Install the following:

- Python
- Visual Studio Code (recommended)
- Git (if cloning the repository)

### Step 1: Obtain the project

Clone the repository:

```powershell
git clone https://github.com/your-username/Movie-Collection-API.git
```

Replace the repository URL with the actual GitHub repository URL.

Navigate into the project folder:

```powershell
cd Movie-Collection-API
```

Alternatively, download the project as a ZIP file, extract it, and open the extracted folder in VS Code.

### Step 2: Create a virtual environment

```powershell
python -m venv .venv
```

### Step 3: Activate the virtual environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate again:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 5: Run the application

```powershell
python app.py
```

The API will be available at:

http://127.0.0.1:5000/

The SQLite database is created automatically at:

`database/movies.db`

### Step 6: Open the API documentation

Open the following address in your browser:

http://127.0.0.1:5000/apidocs/

This opens the interactive Swagger UI documentation, where you can view and test the available endpoints.

## 5. API Reference

### Base URL

```text
http://127.0.0.1:5000
```

### Available Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | /api/v1/movies | Retrieve all movies |
| GET | /api/v1/movies/{movie_id} | Retrieve a movie by ID |
| POST | /api/v1/movies | Create a movie |
| PUT | /api/v1/movies/{movie_id} | Update a movie |
| DELETE | /api/v1/movies/{movie_id} | Delete a movie |

### Movie Data Structure

Each movie contains the following fields:

| Field | Data Type | Description |
|---|---|---|
| id | Integer | Unique movie identifier |
| title | String | Movie title (required) |
| genre | String | Movie genre |
| director | String | Movie director |
| release_year | Integer | Year the movie was released |
| rating | Number | Movie rating from 0 to 10 |
| status | String | Viewing status |
| description | String | Additional movie information |

Allowed viewing statuses:

- Plan to Watch
- Watching
- Completed

### Example Request Body

```json
{
    "title": "Interstellar",
    "genre": "Sci-Fi",
    "director": "Christopher Nolan",
    "release_year": 2014,
    "rating": 9.5,
    "status": "Completed",
    "description": "A team of explorers travels through a wormhole."
}
```

For POST and PUT, the title is required. PUT requires the complete movie data, not just the fields being changed.

### Response and Status Codes

| Status Code | Meaning |
|---|---|
| 200 OK | Request completed successfully |
| 201 Created | Movie successfully created |
| 400 Bad Request | Invalid request body or movie data |
| 404 Not Found | Movie or endpoint does not exist |
| 405 Method Not Allowed | HTTP method is not allowed |

### Example Error Response

```json
{
    "error": "Movie not found."
}
```

## 6. API Design Choices

The Movie Collection API follows RESTful conventions to make its endpoints organized, predictable, and easier to understand.

### Resource-Based URLs

The API uses `/movies` as its primary resource. The plural form represents a collection of movie records.

### API Versioning

The URL includes `/api/v1/` to identify the first version of the API. This allows future versions to introduce changes without immediately affecting existing clients.

### Appropriate HTTP Methods

The API uses HTTP methods according to their intended purpose:

- **GET:** Retrieves movie information.
- **POST:** Creates a new movie record.
- **PUT:** Updates an existing movie record.
- **DELETE:** Removes a movie record.

### JSON Data Format

JSON is used for request bodies and responses because it is lightweight, readable, and widely supported by web applications and API tools.

### Meaningful HTTP Status Codes

The API returns appropriate HTTP status codes to communicate the result of each request. For example, it uses 201 when a movie is created and 404 when a requested movie cannot be found.

### Data Validation

The API validates movie information before saving it. It checks required titles, valid release years, ratings between 0 and 10, and allowed viewing statuses.

## 7. Testing

The API was tested using Postman and Pytest.

### Postman Testing

All five CRUD operations were successfully tested:

- POST: Create a movie
- GET: Retrieve all movies
- GET: Retrieve a movie by ID
- PUT: Update a movie
- DELETE: Delete a movie

### Automated Testing

The project includes five automated tests using Pytest.

Run the tests with:

```powershell
python -m pytest -v
```

The tests verify movie creation, retrieval, updating, and deletion.

## 8. Project Structure

```text
Movie-Collection-API/
│
├── database/
│   └── movies.db
│
├── tests/
│   └── test_movies.py
│
├── documentation/
│   └── openapi.yaml
│
├── postman/
│
├── app.py
├── database.py
├── requirements.txt
└── README.md
```

## 9. Project Information

**Project Name:** Movie Collection API

**Backend:** Python and Flask

**Database:** SQLite

**API Documentation:** Swagger/OpenAPI

**Testing Tools:** Postman and Pytest

**API Version:** 1.0.0



# CI/CD Documentation

## 1. Tools Used

This project uses the following tools for Continuous Integration and Continuous Deployment:

- **GitHub:** Hosts the Movie Collection API source code.
- **GitHub Actions:** Automates testing, artifact creation, and deployment.
- **Render:** Hosts the API and makes it accessible online.
- **Pytest:** Runs automated tests to verify API functionality.
- **Gunicorn:** Runs the Flask application in the production environment.

## 2. CI/CD Pipeline Overview

The project uses GitHub Actions to automate the API development and deployment process.

Pipeline workflow:

1. A developer pushes code changes to the main branch.
2. GitHub Actions automatically starts the workflow.
3. Python dependencies are installed.
4. Automated tests are executed using pytest.
5. If tests pass, a ZIP deployment artifact is created.
6. The artifact is uploaded to GitHub Actions.
7. GitHub Actions triggers deployment to Render.
8. A health check verifies that the deployed API is responding.

## 3. Manual Pipeline Trigger

The workflow can also be triggered manually through GitHub Actions.

Steps:

1. Open the GitHub repository.
2. Navigate to the Actions tab.
3. Select Movie Collection API CI/CD.
4. Click Run workflow.
5. Select the main branch.
6. Click Run workflow again.

The manually triggered workflow runs the testing and artifact creation jobs. Automatic deployment is configured for successful pushes to the main branch.

## 4. Deployment Configuration

The API is deployed using Render.

Build Command:
pip install -r requirements.txt

Start Command:
gunicorn app:app

The deployed API is accessible through its assigned Render URL.

## 5. Automated Testing and Deployment

The pipeline includes three jobs:

### Build and Test API
- Checks out the source code.
- Sets up Python 3.13.
- Installs project dependencies.
- Runs automated tests using pytest.

### Create Deployment Artifact
- Creates a ZIP distribution of the API.
- Excludes unnecessary development files.
- Uploads the ZIP file as a GitHub Actions artifact.

### Deploy API to Render
- Runs only after testing and artifact creation succeed.
- Triggers deployment through the Render Deploy Hook.
- Checks the API health endpoint after deployment.

## 6. Health Check

The API includes a health endpoint:

GET /health

Expected response:

{
    "status": "healthy",
    "message": "Automatic deployment successful!"
}

This endpoint is used to verify that the deployed API is responding successfully.

## 7. Deployment URL

Render Deployment:
https://movie-collection-api-5mvy.onrender.com/

Swagger Documentation:
https://movie-collection-api-5mvy.onrender.com/apidocs/
