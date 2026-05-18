import requests

BASE_URL = "http://127.0.0.1:5000"


# -------------------------
# API FUNCTIONS
# -------------------------

def get_players():
    response = requests.get(f"{BASE_URL}/players")
    print("\nPLAYERS:")
    print(response.json())


def get_fixtures():
    response = requests.get(f"{BASE_URL}/fixtures")
    print("\nFIXTURES:")
    print(response.json())


def get_registrations():
    response = requests.get(f"{BASE_URL}/registrations")
    print("\nREGISTRATIONS:")
    print(response.json())


def add_registration():
    try:
        player_id = int(input("Enter player ID: "))
        fixture_id = int(input("Enter fixture ID: "))

        response = requests.post(
            f"{BASE_URL}/register",
            json={
                "player_id": player_id,
                "fixture_id": fixture_id
            }
        )

        print("\nRESPONSE:")
        print(response.json())

    except ValueError:
        print("Invalid input. IDs must be numbers.")


def delete_registration():
    try:
        reg_id = int(input("Enter registration ID to delete: "))

        response = requests.delete(
            f"{BASE_URL}/registration/{reg_id}"
        )

        print("\nRESPONSE:")
        print(response.json())

    except ValueError:
        print("Invalid input. ID must be a number.")


# -------------------------
# MENU SYSTEM
# -------------------------

def menu():
    while True:
        print("\n==========================")
        print("     NETBALL FLOW CLIENT")
        print("==========================")
        print("1. View Players")
        print("2. View Fixtures")
        print("3. View Registrations")
        print("4. Add Registration")
        print("5. Delete Registration")
        print("6. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            get_players()
        elif choice == "2":
            get_fixtures()
        elif choice == "3":
            get_registrations()
        elif choice == "4":
            add_registration()
        elif choice == "5":
            delete_registration()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")


# -------------------------
# RUN PROGRAM
# -------------------------

if __name__ == "__main__":
    menu()