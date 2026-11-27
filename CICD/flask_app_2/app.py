# Importing Flask and other necessary libraries
from flask import Flask, request, jsonify

# Creating an Instance out of the Flask class
app = Flask(__name__)

def _get_number(payload, key):
    value = payload.get(key)
    if value is None:
        raise ValueError(f"Missing Key: {key}")
    try:
        return float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Field '{key}' MUST BE A NUMBER!!") from exc
    

@app.get('/')
def home():
    return jsonify(
        message="This is the HOMEPAGE of my Flask application, where we are implementing CICD!!",
        endpoints=['/', '/health', '/add', '/subtract', '/multiply', '/divide'],

    )

@app.get('/health')
def health():
    return jsonify(
        status="OK"
    )

@app.post('/add')
def add():
    try:
        payload = request.get_json(silent=True) or {}
        a = _get_number(payload, "a")
        b = _get_number(payload, "b")
        return jsonify(
            operation = "addition",
            result = a + b
        )

    except ValueError as e:
        return jsonify(error=str(e)), 400

@app.post('/subtract')
def subtract():
    payload = request.get_json(silent=True) or {}
    a = _get_number(payload, "a")
    b = _get_number(payload, "b")
    return jsonify(
        operation = "subtraction",
        result = a - b
    )

@app.post('/multiply')
def multiply():
    payload = request.get_json(silent=True) or {}
    a = _get_number(payload, "a")
    b = _get_number(payload, "b")
    return jsonify(
        operation = "multiplication",
        result = a * b
    )

@app.post('/divide')
def divide():
    payload = request.get_json(silent=True) or {}
    a = _get_number(payload, "a")
    b = _get_number(payload, "b")

    if b == 0:
        return jsonify(error="Division by 0 is NOT ALLOWED!!!"), 400
    return jsonify(
        operation = "division",
        result = a / b
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)