import json
import re
import time
from wsgiref.simple_server import make_server


class MyApp:
    def __init__(self):
        self.routes = {}
        self.route_patterns = []

    def route(self, path_pattern):
        def wrapper(func):
            pattern = re.sub(r"<[^>]+>", r"([^/]+)", path_pattern)
            regex = re.compile(f"^{pattern}$")
            self.route_patterns.append((regex, func))
            self.routes[path_pattern] = func
            return func

        return wrapper

    def __call__(self, environ, start_response):
        path = environ.get("PATH_INFO")
        headers = [("Content-type", "application/json")]

        if path in self.routes:
            status = "200 OK"
            response = self.routes[path]()
            start_response(status, headers)
            return [json.dumps(response).encode("utf-8")]

        for pattern, handler in self.route_patterns:
            match = pattern.match(path)
            if match:
                status = "200 OK"
                response = handler(*match.groups())
                start_response(status, headers)
                return [json.dumps(response).encode("utf-8")]

        status = "404 NOT FOUND"
        response = {"error": "Page not found"}
        start_response(status, headers)
        return [json.dumps(response).encode("utf-8")]


app = MyApp()


@app.route("/hello")
def say_hello():
    return {"response": "Hello, world!"}


@app.route("/hello/<name>")
def say_hello_with_name(name):
    return {"response": f"Hello, {name}"}


@app.route("/long_task")
def long_task():
    time.sleep(60)
    return {"response": "VERY LONG TASK!"}


if __name__ == "__main__":
    server = make_server(host="0.0.0.0", port=8000, app=app)
    print("Server has been started")
    server.serve_forever()
