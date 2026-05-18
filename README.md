# Netball Flow

Netball Flow is a backend REST API built using Flask and MySQL to manage players, fixtures, and match registrations for a netball club. The system replaces manual tracking methods such as spreadsheets and provides a structured, scalable database-driven solution.

---

## Features

- Manage players (create, view)
- Manage fixtures (create, view)
- Register players for fixtures
- Track player availability status
- Delete registrations
- Relational database with JOIN queries
- RESTful API design

---

## Technology Stack

- Python
- Flask
- MySQL
- mysql-connector-python
- Requests (client-side testing)
- python-dotenv

---

## Project Structure

app.py - Flask API routes \
db_utils.py - Database logic (queries & operations) \
config.py - Database configuration \
requirements.txt - Dependencies \
.gitignore \
main.py - interactive API client \
netball_systme_db - Database \
README.md

---

## 🗄️ Database Overview

The system uses a relational database with three main tables:

- players → stores player information
- fixtures → stores match details
- registrations → links players to fixtures

Relationships are enforced using foreign keys with cascading deletes to maintain data integrity.

---

## API Endpoints

### Players
- GET /players → Retrieve all players
- POST /players → Add a new player

### Fixtures
- GET /fixtures → Retrieve all fixtures
- POST /fixtures → Add a new fixture

### Registrations
- GET /registrations → View all registrations
- POST /register → Register a player for a fixture
- DELETE /registration/<id> → Delete a registration

API endpoints were tested using Postman to validate GET, POST, and DELETE requests, ensuring correct request handling, response structure, and error handling across all routes. Curl may also be used.

---

## Installation & Setup

### 1. Clone the repository
git clone https://github.com/yourusername/netball-flow.git
cd netball-flow

### 2. Install dependencies
pip install -r requirements.txt

### 3. Set up environment variables
Create a .env file:

DB_HOST=localhost \
DB_USER=your_username \
DB_PASSWORD=your_password \
DB_NAME=netball_system_db

### 4. Run the Flask server
python app.py

### 5. Run the client
python main.py

---

## Example Usage
All endpoints are accessed via:
http://127.0.0.1:5000

### Retrieve and Add Player using postman 
GET /players
POST /players

json
{
  "full_name": "Aisha Khan",
  "position": "Goal Shooter",
  "email": "aisha@example.com"
}

---

### Retrieve registrations and Register Player using postman
GET /registrations
POST /register

json
{
  "player_id": 1,
  "fixture_id": 2,
  "availability_status": "Available"
}

### Delete registrations using postman
DELETE /registration/1

---

## Key Learning Outcomes

- REST API development with Flask
- MySQL database design and relationships
- CRUD operations
- Backend architecture (separation of concerns)
- API testing with Python client
- Secure configuration using environment variables

---

## Future Improvements

- Input validation improvements
- Authentication system (JWT)
- Deployment to cloud (Render / AWS)
- Unit testing with pytest
- Docker containerisation

---
