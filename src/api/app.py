from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import os
import re
import math
from urllib.parse import urlparse

app = Flask(__name__)
CORS(app)

# -----------------------------
# PATH SETUP
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Load model
model = joblib.load(os.path.join(BASE_DIR, "models/real_model.pkl"))

# -----------------------------
# FEATURE FUNCTIONS
# -----------------------------

def has_https(url):
    return 1 if url.startswith("https") else 0

def count_digits(url):
    return sum(c.isdigit() for c in url)

def has_suspicious_words(url):
    keywords = ["login", "secure", "verify", "account", "bank", "update"]
    return 1 if any(word in url.lower() for word in keywords) else 0

def count_subdomains(url):
    domain = urlparse(url).netloc
    return domain.count(".")

def has_ip_address(url):
    pattern = r'\d+\.\d+\.\d+\.\d+'
    return 1 if re.search(pattern, url) else 0

def calculate_entropy(url):
    prob = [float(url.count(c)) / len(url) for c in dict.fromkeys(list(url))]
    return -sum([p * math.log2(p) for p in prob])

# -----------------------------
# FEATURE EXTRACTION (FIXED)
# -----------------------------

def extract_features(url):
    domain = urlparse(url).netloc.replace("www.", "")

    return [[
        len(domain),
        domain.count("."),
        has_https(url),
        1 if "@" in domain else 0,
        1 if "-" in domain else 0,
        count_digits(domain),
        has_suspicious_words(domain),
        count_subdomains(url),
        has_ip_address(url),
        calculate_entropy(domain)
    ]]

# -----------------------------
# OPTIONAL: ROOT ROUTE (NO 404)
# -----------------------------

@app.route("/")
def home():
    return "Phishing Detection API is running 🚀"

# -----------------------------
# API ROUTE
# -----------------------------

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    url = data.get("url")

    if not url:
        return jsonify({"error": "No URL provided"}), 400

    features = extract_features(url)

    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0][1]  # phishing probability

    return jsonify({
        "url": url,
        "prediction": int(prediction),
        "confidence": float(probability)
    })

# -----------------------------
# RUN
# -----------------------------

if __name__ == "__main__":
    app.run(debug=True)