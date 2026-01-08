from flask import Flask, request, make_response, render_template

app = Flask(__name__)


@app.route("/")
def index():
    user_input = request.args.get("input", "")

    csp_header = "script-src 'self';"

    response = make_response(render_template("index.html", user_input=user_input))
    response.headers["Content-Security-Policy"] = csp_header

    return response


if __name__ == "__main__":
    app.run(debug=True, port=8080)
