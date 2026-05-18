# Netball Flow

Netball Flow is a backend REST API built using Flask and MySQL to manage players, fixtures, and match registrations for a netball club. The system replaces manual tracking methods such as spreadsheets and provides a structured, scalable database-driven solution.

---

## 🚀 Features

- Manage players (create, view)
- Manage fixtures (create, view)
- Register players for fixtures
- Track player availability status
- Delete registrations
- Relational database with JOIN queries
- RESTful API design

---

## 🧠 Tech Stack

- Python
- Flask
- MySQL
- mysql-connector-python
- Requests (client-side testing)
- python-dotenv

---

## 🏗️ Project Structure

app.py              # Flask API routes
db_utils.py         # Database logic (queries & operations)
config.py           # Database configuration
requirements.txt    # Dependencies
.gitignore
main.py         # Interactive API client
│
├── sql/
│   └── schema.sql      # Database structure
│
└── README.md

---

## 🗄️ Database Overview

The system uses a relational database with three main tables:

- players → stores player information
- fixtures → stores match details
- registrations → links players to fixtures

Relationships are enforced using foreign keys with cascading deletes to maintain data integrity.

---

## 🔌 API Endpoints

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

---

## ⚙️ Installation & Setup

### 1. Clone the repository
git clone https://github.com/yourusername/netball-flow.git
cd netball-flow

### 2. Install dependencies
pip install -r requirements.txt

### 3. Set up environment variables
Create a .env file:

DB_HOST=localhost
DB_USER=your_username
DB_PASSWORD=your_password
DB_NAME=netball_system_db

### 4. Run the Flask server
python app.py

### 5. Run the client
python client/main.py

---

## 🧪 Example Usage

### Add Player
POST /players
{
  "full_name": "Aisha Khan",
  "position": "Goal Shooter",
  "email": "aisha@example.com"
}

---

### Register Player
POST /register
{
  "player_id": 1,
  "fixture_id": 2,
  "availability_status": "Available"
}

---

## 🧩 Key Learning Outcomes

- REST API development with Flask
- MySQL database design and relationships
- CRUD operations
- Backend architecture (separation of concerns)
- API testing with Python client
- Secure configuration using environment variables

---

## 📌 Future Improvements

- Input validation improvements
- Authentication system (JWT)
- Deployment to cloud (Render / AWS)
- Unit testing with pytest
- Docker containerisation

---

## 👨‍💻 Author

Built as a backend portfolio project demonstrating Python, Flask, and MySQL development skills.