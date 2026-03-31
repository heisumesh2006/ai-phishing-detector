# 🚀 AI-Powered Phishing Detection Browser Extension

## 📌 Overview

This project is a real-time phishing detection system using Machine Learning.
It analyzes website URLs and detects whether they are phishing or safe.

---

## 🧠 Features

- Real-time phishing detection
- Machine learning model trained on real + synthetic datasets
- Flask API backend
- Chrome extension integration
- Confidence score for predictions

---

## 🏗️ Tech Stack

- Python (Flask, Scikit-learn)
- JavaScript (Chrome Extension)
- Machine Learning

---

## 📂 Project Structure

```
phishing-detector/
│
├── data/
├── models/
├── src/
├── extension/
```

---

## ⚙️ How to Run

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Run API

```
python src/api/app.py
```

### 3. Load Extension

- Go to chrome://extensions/
- Enable Developer Mode
- Load `extension/` folder

---

## 🎯 Result

Detects phishing websites in real-time with ~95% accuracy.

---

## 🚀 Future Improvements

- Deep learning model
- WHOIS/domain features
- Cloud deployment
- UI enhancements
