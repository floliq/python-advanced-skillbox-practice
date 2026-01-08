from flask import Flask, jsonify, request, Response

app = Flask(__name__)


@app.route("/", methods=["GET"])
def handler():
    print(request.headers)
    return jsonify({"Hello": "User"})


@app.route("/", methods=["POST"])
def post_handler():
    data = request.json
    return jsonify(data)


@app.after_request
def add_cors(response: Response):
    response.headers["Access-Control-Allow-Origin"] = "https://www.google.com"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type, X-My-Fancy-Header"
    return response


if __name__ == "__main__":
    app.run(port=8080, debug=True)
