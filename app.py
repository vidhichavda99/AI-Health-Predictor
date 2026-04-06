from flask import Flask, render_template, request, redirect, session
import pickle
import numpy as np

# 🔥 App setup
app = Flask(__name__, template_folder="Templates")
app.secret_key = "secret123"

# 🔐 Default Login
USERNAME = "admin"
PASSWORD = "1234"

# 🤖 Load Model
model = pickle.load(open("model.pkl", "rb"))

# 🔹 Home
@app.route("/")
def index():
    return render_template("index.html")

# 🔹 Login
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == USERNAME and password == PASSWORD:
            session["user"] = username
            return redirect("/dashboard")
        else:
            return "Invalid Login ❌"

    return render_template("login.html")

# 🔹 Dashboard
@app.route("/dashboard")
def dashboard():
    if "user" in session:
        return render_template("dashboard.html", user=session["user"])
    return redirect("/login")

# 🔹 Prediction
@app.route("/predict", methods=["POST"])
def predict():
    if "user" not in session:
        return redirect("/login")

    try:
        pregnancies = float(request.form.get("pregnancies"))
        glucose = float(request.form.get("glucose"))
        bp = float(request.form.get("bp"))
        skin = float(request.form.get("skin"))
        insulin = float(request.form.get("insulin"))
        bmi = float(request.form.get("bmi"))
        dpf = float(request.form.get("dpf"))
        age = float(request.form.get("age"))

        sample = np.array([[pregnancies, glucose, bp, skin, insulin, bmi, dpf, age]])

        prediction = model.predict(sample)[0]

        if prediction == 1:
            result = "High Risk of Diabetes ⚠️"
        else:
            result = "Low Risk ✅"

        return render_template("dashboard.html", result=result, user=session["user"])

    except Exception as e:
        return f"Error: {e}"

# 🔹 Logout
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")

# 🔹 Run
if __name__ == "__main__":
    app.run(debug=True)