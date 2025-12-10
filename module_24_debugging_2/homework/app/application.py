from flask import Flask
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)
metrics = PrometheusMetrics(app)


@app.route("/test/<int:num_1>/<int:num_2>")
@metrics.counter(
    name="task_total_requests_total",
    description="Tracks the count of division API calls with status code labels",
    labels={"status": lambda resp: resp.status_code},
)
def divide(num_1, num_2):
    if num_2 == 0:
        raise ZeroDivisionError("Can't divide by zero")
    result = num_1 / num_2
    return {"answer": result}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
