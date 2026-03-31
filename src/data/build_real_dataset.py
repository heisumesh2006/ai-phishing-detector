import os
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pandas as pd
import random

# -----------------------------
# LOAD REAL DATA
# -----------------------------

with open(os.path.join(BASE_DIR, "data/raw/real/phish_real.txt"), "r") as f:
    phish_urls = f.read().splitlines()

with open(os.path.join(BASE_DIR, "data/raw/real/legit_real.txt"), "r") as f:
    legit_urls = f.read().splitlines()

# Limit size (balance dataset)
phish_urls = phish_urls[:1500]
legit_urls = legit_urls[:1500]

# -----------------------------
# CREATE DATASET
# -----------------------------

data = []

for url in phish_urls:
    data.append([url, 1])

for url in legit_urls:
    data.append([url, 0])

# Shuffle
random.shuffle(data)

df = pd.DataFrame(data, columns=["url", "label"])

# Save
df.to_csv(os.path.join(BASE_DIR, "data/raw/real/real_dataset.csv"), index=False)
print("✅ Real dataset created: real_dataset.csv")
print(df.head())