# Password Manager

This project is a secure password manager built with a FastAPI backend and a Next.js frontend. It allows users to store, manage, and generate passwords securely.

## Features

- **User Authentication**: Users can sign up and log in to their accounts.
- **Password Management**: Create, read, update, and delete passwords.
- **Password Generation**: Generate strong, random passwords.
- **Password Strength Assessment**: Assess the strength of passwords based on various criteria.
- **Secure Storage**: Passwords are encrypted before being stored in the database.

## Tech Stack

- **Backend**: FastAPI, SQLite
- **Frontend**: Next.js, TypeScript
- **Database**: SQLite
- **Encryption**: Custom encryption methods for secure password storage

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd password-manager
   ```

2. Set up the backend:
   - Navigate to the `backend` directory.
   - Install dependencies:
     ```
     pip install -r requirements.txt
     ```

3. Set up the frontend:
   - Navigate to the `frontend` directory.
   - Install dependencies:
     ```
     npm install
     ```

4. Configure environment variables:
   - Copy `.env.example` to `.env` and update the values as needed.

5. Run the application:
   - Start the backend:
     ```
     uvicorn app.main:app --reload
     ```
   - Start the frontend:
     ```
     npm run dev
     ```

## Usage

- Access the application at `http://localhost:3000`.
- Use the signup page to create a new account.
- Log in to manage your passwords.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.