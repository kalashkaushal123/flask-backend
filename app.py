from flask import Flask, jsonify

app = Flask(__name__)

students = [
    {
        "id": 1,
        "name": "John Doe",
        "course": "Python",
        "age": 21
    },
    {
        "id": 2,
        "name": "Jane Smith",
        "course": "JavaScript",
        "age": 23
    },
    {
        "id": 3,
        "name": "Alice Johnson",
        "course": "Java",
        "age": 25
    },
]

@app.route('/')
def home():
    return jsonify({
        "message": "Flask Backend is Running Successfully",
        "Status": "Success"
    })

@app.route("/api/students", methods=["GET"])
def get_students():
    return jsonify(students)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "Healthy"}), 200

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=False)