import os
from datetime import datetime
from typing import List

from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from pydantic import ValidationError

from .schemas import CreateClientRequest, CreateParkingRequest, ParkingCarRequest

load_dotenv()

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    from .models import Client, Parking, ClientParking

    @app.before_request
    def before_request_func():
        db.create_all()

    @app.teardown_appcontext
    def shutdown_session(exception=None):
        db.session.remove()

    @app.route("/clients", methods=["GET"])
    def get_clients():
        users: List[Client] = db.session.query(Client).all()
        users_list = [u.to_json() for u in users]
        return jsonify(users_list), 200

    @app.route("/clients/<int:client_id>", methods=["GET"])
    def get_client(client_id):
        client = db.session.get(Client, client_id)

        if not client:
            return jsonify({"error": "Client not found"}), 404

        return jsonify(client.to_json()), 200

    @app.route("/clients", methods=["POST"])
    def create_client():
        try:
            validated_data = CreateClientRequest(**request.json)

            new_user = Client(
                name=validated_data.name,
                surname=validated_data.surname,
                credit_card=validated_data.credit_card,
                car_number=validated_data.car_number,
            )

            db.session.add(new_user)
            db.session.commit()

            return jsonify(new_user.to_json()), 201

        except ValidationError as e:
            return jsonify({"error": "Validation error", "details": e.errors()}), 400
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    @app.route("/parkings", methods=["GET"])
    def get_parking():
        parking: List[Parking] = db.session.query(Parking).all()
        parking_list = [u.to_json() for u in parking]
        return jsonify(parking_list), 200

    @app.route("/parkings", methods=["POST"])
    def create_parking():
        try:
            validated_data = CreateParkingRequest(**request.json)

            if validated_data.count_available_places > validated_data.count_places:
                return (
                    jsonify(
                        {
                            "error": "Validation failed",
                            "details": f"Available parking spaces ({validated_data.count_available_places}) "
                            f"cannot exceed total spaces ({validated_data.count_places})",
                        }
                    ),
                    400,
                )

            new_parking = Parking(
                address=validated_data.address,
                opened=validated_data.opened,
                count_places=validated_data.count_places,
                count_available_places=validated_data.count_available_places,
            )

            db.session.add(new_parking)
            db.session.commit()

            return jsonify(new_parking.to_json()), 201
        except ValidationError as e:
            return jsonify({"error": "Validation error", "details": e.errors()}), 400
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    @app.route("/client_parkings", methods=["GET"])
    def get_client_parkings():
        client_parkings: List[ClientParking] = db.session.query(ClientParking).all()
        client_parkings_list = [u.to_json() for u in client_parkings]
        return jsonify(client_parkings_list), 200

    @app.route("/client_parkings", methods=["POST"])
    def start_parking_car():
        try:
            validated_data = ParkingCarRequest(**request.json)

            client_id = validated_data.client_id
            parking_id = validated_data.parking_id

            client = db.session.get(Client, client_id)
            if not client:
                return jsonify({"error": "Client not found"}), 404

            parking = db.session.get(Parking, parking_id)
            if not parking:
                return jsonify({"error": "Parking not found"}), 404

            if not parking.opened:
                return jsonify({"error": "Parking is closed"}), 400

            if parking.count_available_places <= 0:
                return jsonify({"error": "No available parking spaces"}), 400

            existing_parking = (
                db.session.query(ClientParking)
                .filter_by(client_id=client_id, parking_id=parking_id, time_out=None)
                .first()
            )

            if existing_parking:
                return jsonify({"error": "Client is already on this parking"}), 400

            parking.count_available_places -= 1

            new_client_parking = ClientParking(
                client_id=client_id,
                parking_id=parking_id,
                time_in=datetime.now(),
                time_out=None,
            )

            db.session.add(new_client_parking)
            db.session.commit()

            return jsonify(new_client_parking.to_json()), 201
        except ValidationError as e:
            return jsonify({"error": "Validation error", "details": e.errors()}), 400

        except Exception as e:
            return jsonify({"error": str(e)}), 500

    @app.route("/client_parkings", methods=["DELETE"])
    def stop_parking_car():
        try:
            validated_data = ParkingCarRequest(**request.json)

            client_id = validated_data.client_id
            parking_id = validated_data.parking_id

            client = db.session.get(Client, client_id)
            if not client:
                return jsonify({"error": "Client not found"}), 404

            if not client.credit_card:
                return jsonify({"error": "Client didn't connect credit card"}), 400

            parking = db.session.get(Parking, parking_id)
            if not parking:
                return jsonify({"error": "Parking not found"}), 404

            client_parking = (
                db.session.query(ClientParking)
                .filter_by(client_id=client_id, parking_id=parking_id, time_out=None)
                .first()
            )

            if not client_parking:
                return (
                    jsonify(
                        {
                            "error": "No active parking record found",
                        }
                    ),
                    400,
                )

            parking.count_available_places += 1
            client_parking.time_out = datetime.now()
            db.session.commit()

            return jsonify(client_parking.to_json()), 201
        except ValidationError as e:
            return jsonify({"error": "Validation error", "details": e.errors()}), 400

        except Exception as e:
            return jsonify({"error": str(e)}), 500

    return app
