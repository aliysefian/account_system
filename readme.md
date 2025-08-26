# FastAPI Account System

A FastAPI-based account management system with SQLite database and JWT authentication, allowing user registration, login, and quantity retrieval by account number.

## Features

- User registration with unique account number and email
- JWT-based authentication
- SQLite database for persistent storage
- Protected endpoint to retrieve quantity by account number
- Input validation and error handling
- Interactive API documentation via Swagger UI

## Prerequisites

- Python 3.8 or higher
- pip for package installation

## Project Structure

```
account_system/
├── main.py              # Main FastAPI application
├── database.py         # Database configuration
├── models.py           # SQLAlchemy models
├── schemas.py          # Pydantic schemas
├── crud.py             # CRUD operations
├── auth.py             # JWT authentication logic
├── requirements.txt    # Project dependencies
└── README.md           # This file
```

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd account_system
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. Start the FastAPI server:
   ```bash
   uvicorn main:app --reload
   ```

2. Access the API at:
   - Application: `http://localhost:8000`
   - Interactive API docs: `http://localhost:8000/docs`
   - OpenAPI schema: `http://localhost:8000/openapi.json`

## API Endpoints

- **POST /register**: Create a new user
  - Body: `{"account_number": "string", "email": "string", "password": "string"}`
  - Response: User details
- **POST /login**: Authenticate user and get JWT token
  - Body: `{"email": "string", "password": "string"}`
  - Response: `{"access_token": "string", "token_type": "bearer"}`
- **GET /quantity/{account_number}**: Get quantity for an account number
  - Headers: `Authorization: Bearer <token>`
  - Response: `{"account_number": "string", "quantity": float}`

## Usage Example

1. Register a user:
   ```bash
   curl -X POST "http://localhost:8000/register" -H "Content-Type: application/json" -d '{"account_number": "12345", "email": "user@example.com", "password": "securepassword"}'
   ```

2. Login to get JWT token:
   ```bash
   curl -X POST "http://localhost:8000/login" -H "Content-Type: application/json" -d '{"email": "user@example.com", "password": "securepassword"}'
   ```

3. Get quantity (use token from login response):
   ```bash
   curl -X GET "http://localhost:8000/quantity/12345" -H "Authorization: Bearer <token>"
   ```

## Security Considerations

- Replace the `SECRET_KEY` in `auth.py` with a secure, randomly generated key
- Use HTTPS in production
- Implement rate limiting for production use
- Securely store sensitive data
- Consider adding additional input validation

## Development

- The `--reload` flag in `uvicorn` enables auto-reload during development
- Use the interactive API documentation at `/docs` for testing
- The SQLite database (`users.db`) is created automatically in the project directory

## Dependencies

- fastapi: Web framework
- uvicorn: ASGI server
- python-jose[cryptography]: JWT handling
- passlib[bcrypt]: Password hashing
- python-multipart: Form data handling
- sqlalchemy: ORM for SQLite

