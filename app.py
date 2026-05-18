from flask import Flask, jsonify, request
import db_utils

app = Flask(__name__)


# -------------------------
# PLAYERS
# -------------------------

@app.route("/players", methods=["GET"])
def get_players():
    data = db_utils.get_all_players()
    return jsonify(data), 200


@app.route("/players", methods=["POST"])
def create_player():
    try:
        data = request.json

        full_name = data.get("full_name")
        position = data.get("position")
        email = data.get("email")

        if not full_name or not position or not email:
            return jsonify({"error": "Missing required fields"}), 400

        success = db_utils.add_player(full_name, position, email)

        if success:
            return jsonify({"message": "Player added successfully"}), 201
        else:
            return jsonify({"error": "Failed to add player"}), 500

    except Exception:
        return jsonify({"error": "Invalid request"}), 400


# -------------------------
# FIXTURES
# -------------------------

@app.route("/fixtures", methods=["GET"])
def get_fixtures():
    data = db_utils.get_all_fixtures()
    return jsonify(data), 200


@app.route("/fixtures", methods=["POST"])
def create_fixture():
    try:
        data = request.json

        opponent = data.get("opponent")
        fixture_date = data.get("fixture_date")
        location = data.get("location")

        if not opponent or not fixture_date or not location:
            return jsonify({"error": "Missing required fields"}), 400

        success = db_utils.add_fixture(opponent, fixture_date, location)

        if success:
            return jsonify({"message": "Fixture added successfully"}), 201
        else:
            return jsonify({"error": "Failed to add fixture"}), 500

    except Exception:
        return jsonify({"error": "Invalid request"}), 400


# -------------------------
# REGISTRATIONS
# -------------------------

@app.route("/registrations", methods=["GET"])
def get_registrations():
    data = db_utils.get_all_registrations()
    return jsonify(data), 200


@app.route("/register", methods=["POST"])
def register_player():
    try:
        data = request.json

        player_id = data.get("player_id")
        fixture_id = data.get("fixture_id")
        availability_status = data.get("availability_status", "Available")

        if not player_id or not fixture_id:
            return jsonify({"error": "Missing required fields"}), 400

        success = db_utils.add_registration(
            player_id,
            fixture_id,
            availability_status
        )

        if success:
            return jsonify({"message": "Registration created successfully"}), 201
        else:
            return jsonify({"error": "Failed to create registration"}), 500

    except Exception:
        return jsonify({"error": "Invalid request"}), 400


@app.route("/registration/<int:registration_id>", methods=["DELETE"])
def delete_registration(registration_id):
    success = db_utils.delete_registration(registration_id)

    if success:
        return jsonify({"message": "Registration deleted"}), 200
    else:
        return jsonify({"error": "Registration not found"}), 404


# -------------------------
# RUN APP
# -------------------------

if __name__ == "__main__":
    app.run(debug=True)