# Password Manager Backend

This is the backend component of the Password Manager application. It is built using FastAPI and SQLite, providing a secure and efficient way to manage user passwords.

## Features

- **User Authentication**: Supports user signup and login functionality.
- **Password Management**: Allows users to create, read, update, and delete passwords.
- **Password Generation**: Includes a password generator for creating strong passwords.
- **Password Strength Assessment**: Evaluates the strength of passwords based on various criteria.
- **Data Encryption**: Ensures that passwords are stored securely using encryption.

## Project Structure

```
backend/
├── app/
│   ├── api/                # Contains API endpoints for authentication and password management
│   ├── models/             # Defines data models for the application
│   ├── schemas/            # Pydantic schemas for request and response validation
│   ├── services/           # Contains business logic for encryption, password generation, and strength assessment
│   ├── db/                 # Database connection and migrations
│   └── config.py           # Configuration settings for the application
├── requirements.txt         # Python dependencies for the backend
└── pyproject.toml          # Project dependencies and configurations
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd password-manager/backend
   ```

2. Create a virtual environment and activate it:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Running the Application

To run the backend application, execute the following command:
```
uvicorn app.main:app --reload
```

The application will be available at `http://127.0.0.1:8000`.

## API Documentation

The API documentation can be accessed at `http://127.0.0.1:8000/docs` after running the application.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.