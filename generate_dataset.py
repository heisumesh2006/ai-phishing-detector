import random
import pandas as pd

# -----------------------------
# CONFIG
# -----------------------------
NUM_SAMPLES = 3000  # total legit + phishing (150 each)

# -----------------------------
# LEGITIMATE DOMAINS
# -----------------------------
legit_domains = [
    "google.com", "amazon.com", "facebook.com", "microsoft.com",
    "apple.com", "netflix.com", "github.com", "stackoverflow.com",
    "linkedin.com", "twitter.com", "instagram.com", "wikipedia.org"
]

# -----------------------------
# PHISHING GENERATION PART
# -----------------------------
keywords = ["login", "secure", "update", "verify", "account", "bank"]
tlds = [".xyz", ".info", ".ru", ".top", ".tk", ".ml"]

def generate_phishing_url():
    base = random.choice(legit_domains).split('.')[0]

    # Typo variations
    variations = [
        base.replace('o', '0'),
        base.replace('a', '@'),
        base + random.choice(keywords),
        random.choice(keywords) + base,
        base + "-secure",
        base + "-login"
    ]

    domain = random.choice(variations)
    tld = random.choice(tlds)

    return f"http://{domain}{tld}"

# -----------------------------
# GENERATE DATA
# -----------------------------
data = []

# Legit URLs
for _ in range(NUM_SAMPLES // 2):
    url = "https://" + random.choice(legit_domains)
    data.append([url, 0])

# Phishing URLs
for _ in range(NUM_SAMPLES // 2):
    url = generate_phishing_url()
    data.append([url, 1])

# Shuffle dataset
random.shuffle(data)

# -----------------------------
# SAVE DATASET
# -----------------------------
df = pd.DataFrame(data, columns=["url", "label"])

file_name = "phishing_dataset.csv"
df.to_csv(file_name, index=False)

print(f"✅ Dataset generated and saved as {file_name}")
print(df.head())