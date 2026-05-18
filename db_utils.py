import mysql.connector
from config import db_config


# -------------------------
# CONNECTION HELPER
# -------------------------

def get_connection():
    return mysql.connector.connect(**db_config)


# -------------------------
# PLAYERS
# -------------------------

def get_all_players():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM players")
    result = cursor.fetchall()

    cursor.close()
    db.close()
    return result


def add_player(full_name, position, email):
    db = get_connection()
    cursor = db.cursor()

    try:
        query = """
        INSERT INTO players (full_name, position, email)
        VALUES (%s, %s, %s)
        """
        cursor.execute(query, (full_name, position, email))
        db.commit()
        return True

    except Exception:
        db.rollback()
        return False

    finally:
        cursor.close()
        db.close()


# -------------------------
# FIXTURES
# -------------------------

def get_all_fixtures():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM fixtures")
    result = cursor.fetchall()

    cursor.close()
    db.close()
    return result


def add_fixture(opponent, fixture_date, location):
    db = get_connection()
    cursor = db.cursor()

    try:
        query = """
        INSERT INTO fixtures (opponent, fixture_date, location)
        VALUES (%s, %s, %s)
        """
        cursor.execute(query, (opponent, fixture_date, location))
        db.commit()
        return True

    except Exception:
        db.rollback()
        return False

    finally:
        cursor.close()
        db.close()


# -------------------------
# REGISTRATIONS
# -------------------------

def get_all_registrations():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    query = """
    SELECT 
        r.registration_id,
        p.full_name,
        p.position,
        f.opponent,
        f.fixture_date,
        r.availability_status
    FROM registrations r
    JOIN players p ON r.player_id = p.player_id
    JOIN fixtures f ON r.fixture_id = f.fixture_id
    """

    cursor.execute(query)
    result = cursor.fetchall()

    cursor.close()
    db.close()
    return result


def add_registration(player_id, fixture_id, availability_status="Available"):
    db = get_connection()
    cursor = db.cursor()

    try:
        query = """
        INSERT INTO registrations (player_id, fixture_id, availability_status)
        VALUES (%s, %s, %s)
        """
        cursor.execute(query, (player_id, fixture_id, availability_status))
        db.commit()
        return True

    except Exception:
        db.rollback()
        return False

    finally:
        cursor.close()
        db.close()


def delete_registration(registration_id):
    db = get_connection()
    cursor = db.cursor()

    try:
        query = "DELETE FROM registrations WHERE registration_id = %s"
        cursor.execute(query, (registration_id,))
        db.commit()

        return cursor.rowcount > 0

    except Exception:
        db.rollback()
        return False

    finally:
        cursor.close()
        db.close()