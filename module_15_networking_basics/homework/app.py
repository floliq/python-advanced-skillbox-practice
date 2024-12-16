from flask import Flask, request, jsonify, abort

from models import (
    init_db,
    add_room_to_db,
    get_all_rooms,
    DATA,
    get_room,
    reserve_room_to_db,
)

app: Flask = Flask(__name__)


@app.route("/room")
def get_rooms():
    try:
        rooms = get_all_rooms()
        return jsonify(rooms=[room.to_dict() for room in rooms]), 200
    except Exception as err:
        return jsonify(error=str(err)), 500


@app.route("/add-room", methods=["POST"])
def add_room():
    data = request.json
    required_fields = ["floor", "guestNum", "beds", "price"]
    if not all(field in data for field in required_fields):
        return (
            jsonify(error="Missing required fields: 'floor', 'guestNum', 'beds', 'price'"),
            400,
        )
    try:
        floor = data["floor"]
        guest_num = data["guestNum"]
        beds = data["beds"]
        price = data["price"]
        new_room_id = add_room_to_db(floor, guest_num, beds, price)
        return (
            jsonify(
                roomId=new_room_id,
                floor=floor,
                guestNum=guest_num,
                beds=beds,
                price=price,
                reserved=False,
            ),
            201,
        )
    except Exception as err:
        return jsonify(error=str(err)), 500


@app.route("/booking", methods=["POST"])
def reserve_room():
    try:
        data = request.json
        if "roomId" not in data:
            return jsonify(error="Missing roomId"), 400
        room = get_room(data["roomId"])
        if not room:
            return jsonify(error="Room is reserved or not found"), 409
        reserve_room_to_db(room.id)
        room.reserved = True
        return jsonify(room.to_dict()), 200
    except Exception as err:
        return jsonify(error=str(err)), 500


if __name__ == "__main__":
    init_db(DATA)
    app.config["WTF_CSRF_ENABLED"] = False
    app.run(debug=True)
