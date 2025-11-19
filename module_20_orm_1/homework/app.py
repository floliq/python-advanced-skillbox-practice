from flask import Flask

from routing import app_route
from models import Base, engine

app = Flask(__name__)


@app.before_request
def before_request_func():
    Base.metadata.create_all(engine)


app.register_blueprint(app_route)


if __name__ == "__main__":
    app.run(debug=True, port=8000)
