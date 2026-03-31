import os

# Get project root path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pandas as pd
import re
import math
from urllib.parse import urlparse

# Load dataset
df = pd.read_csv(os.path.join(BASE_DIR, "data/raw/real/real_dataset.csv"))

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
    entropy = -sum([p * math.log2(p) for p in prob])
    return entropy

# -----------------------------
# FEATURE EXTRACTION
# -----------------------------

features = []

for url in df["url"]:
    feature_vector = [
        len(url),                     # URL length
        url.count("."),               # dots
        has_https(url),               # https
        1 if "@" in url else 0,       # @
        1 if "-" in url else 0,       # dash
        count_digits(url),            # digits
        has_suspicious_words(url),    # keywords
        count_subdomains(url),        # subdomains 🔥 NEW
        has_ip_address(url),          # IP 🔥 NEW
        calculate_entropy(url)        # entropy 🔥 NEW
    ]
    
    features.append(feature_vector)

# Create DataFrame
feature_df = pd.DataFrame(features, columns=[
    "url_length",
    "num_dots",
    "https",
    "has_at",
    "has_dash",
    "num_digits",
    "has_keywords",
    "subdomains",
    "has_ip",
    "entropy"
])

# Add label
feature_df["label"] = df["label"]

# Save
feature_df.to_csv(os.path.join(BASE_DIR, "data/processed/real/processed_dataset.csv"), index=False)

print("✅ Advanced feature extraction complete!")
print(feature_df.head())