from flask import Flask, render_template, request, redirect, jsonify, send_file
import time
import os

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# --------------------------
# Routes
# --------------------------

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form["username"] == "admin" and request.form["password"] == "admin123":
            return redirect("/dashboard")
        return render_template("login.html", error="Invalid Credentials")
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/form", methods=["GET", "POST"])
def form_page():
    message = ""
    if request.method == "POST":
        message = "Form submitted successfully!"
    return render_template("form.html", message=message)

@app.route("/table")
def table():
    users = [
        {"id": 1, "name": "Alice", "role": "Admin"},
        {"id": 2, "name": "Bob", "role": "User"},
        {"id": 3, "name": "Charlie", "role": "Manager"},
    ]
    return render_template("table.html", users=users)

@app.route("/upload", methods=["GET", "POST"])
def upload():
    message = ""
    if request.method == "POST":
        file = request.files["file"]
        file.save(os.path.join(UPLOAD_FOLDER, file.filename))
        message = f"{file.filename} is Uploaded successfully!"
    return render_template("upload.html", message=message)

@app.route("/download")
def download():
    filepath = "sample.txt"
    with open(filepath, "w") as f:
        f.write("This is a sample file for downloading.")
    return send_file(filepath, as_attachment=True)

# --------------------------
# API Endpoints
# --------------------------

@app.route("/api/data")
def get_data():
    return jsonify({"products": ["Laptop", "Mouse", "Keyboard"]})

@app.route("/api/create", methods=["POST"])
def create_item():
    data = request.json
    return jsonify({"status": "success", "received": data})

@app.route("/api/delay")
def delayed_api():
    time.sleep(3)
    return jsonify({"message": "Delayed response received"})

@app.route("/mock")
def mock():
    return render_template("mock.html")

# --------------------------
# Run App
# --------------------------

if __name__ == "__main__":
    app.run(debug=True, port=5001)

