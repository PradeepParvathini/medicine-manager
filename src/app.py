import re
from flask import Flask, request, jsonify

app = Flask(__name__)

# Dummy user data
users = {
    "test@example.com": {
        "password": "password123"
    }
}

# Regex for email validation
EMAIL_REGEX = re.compile(r'[^@]+@[^@]+\.[^@]+')

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    if not EMAIL_REGEX.match(email):
        return jsonify({"error": "Invalid email format"}), 400

    user = users.get(email)

    if user and user["password"] == password:
        return jsonify({"message": "Login successful"}), 200
    else:
        return jsonify({"error": "Invalid credentials"}), 401

if __name__ == '__main__':
    app.run(debug=True)