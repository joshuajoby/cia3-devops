import time
from flask import Flask, jsonify, request, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
REQUESTS = Counter("app_requests_total", "Total HTTP requests", ["path", "status"])
LATENCY = Histogram("app_request_seconds", "Request latency in seconds", ["path"])

@app.before_request
def start_timer():
    request.start = time.time()

@app.after_request
def record(resp):
    path = request.url_rule.rule if request.url_rule else "unknown"
    if path != "/metrics":
        REQUESTS.labels(path, str(resp.status_code)).inc()
        LATENCY.labels(path).observe(time.time() - request.start)
    return resp

@app.get("/")
def home():
    return jsonify(message="CIA 3 DevOps Mini Project", version="1.0")

@app.get("/health")
def health():
    return jsonify(status="ok")

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
