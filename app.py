# app.py
from flask import Flask, render_template, request, redirect, url_for, session
import pickle
from trusted_facts import check_fact

app = Flask(__name__)
app.secret_key = "secret123"

# --- Load ML model and vectorizer ---
with open("model.pkl", "rb") as f:
    model_data = pickle.load(f)
    model = model_data["model"]
    vectorizer = model_data["vectorizer"]

# --- Simple in-memory user database ---
users = {}

# --- Home Route ---
@app.route("/")
def home():
    return render_template("home.html")

# --- Signup Route ---
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username in users:
            return "User already exists!"
        users[username] = password
        return redirect(url_for("login"))
    return render_template("signup.html")

# --- Login Route ---
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username in users and users[username] == password:
            session["user"] = username
            return redirect(url_for("predict"))
        else:
            return "Invalid credentials!"
    return render_template("login.html")

# --- Logout Route ---
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("home"))

# --- Predict Route ---
@app.route("/predict", methods=["GET", "POST"])
def predict():
    if "user" not in session:
        return redirect(url_for("login"))

    result = ""
    confidence = 0
    source_url = None
    news_text = ""

    if request.method == "POST":
        news_text = request.form["news_text"]

        # --- Trusted Fact Check ---
        result, confidence, source_url = check_fact(news_text)

        # --- ML fallback if not verified ---
        if confidence == 0:
            X_vect = vectorizer.transform([news_text])
            pred_class = model.predict(X_vect)[0]
            decision_score = model.decision_function(X_vect)[0]
            confidence = round(1 / (1 + pow(2.71828, -decision_score)) * 100, 2)
            result = "Real" if pred_class == 1 else "Fake"
            source_url = None

    return render_template(
        "predict.html",
        result=result,
        confidence=confidence,
        source_url=source_url,
        news_text=news_text,
        verified=(confidence==100)
    )


if __name__ == "__main__":
    app.run(debug=True)
