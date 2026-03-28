# 🍔 DeliverIQ — Food Delivery Time Predictor
### ML + Flask + Google Maps API

---

## 📁 Project Structure

```
food_delivery_predictor/
│
├── app.py                  ← Flask backend (main server)
├── requirements.txt        ← Python libraries to install
│
├── model/
│   ├── train_model.py      ← Run once to create model.pkl
│   └── model.pkl           ← Trained ML model (auto-created)
│
├── templates/
│   └── index.html          ← Frontend HTML page
│
└── static/
    ├── css/style.css       ← Styling
    └── js/main.js          ← Frontend JavaScript
```

---

## ✅ STEP-BY-STEP SETUP GUIDE

### STEP 1 — Install Python
- Download Python 3.10+ from https://python.org
- During install, ✅ check "Add Python to PATH"
- Open CMD and verify: `python --version`

---

### STEP 2 — Open VS Code
- Open VS Code
- File → Open Folder → Select `food_delivery_predictor`

---

### STEP 3 — Open Terminal in VS Code
- Press `Ctrl + `` (backtick) OR  View → Terminal

---

### STEP 4 — Install Required Libraries
Paste this in terminal:
```
pip install -r requirements.txt
```

---

### STEP 5 — Train the ML Model (Run ONCE)
```
cd model
python train_model.py
cd ..
```
This creates `model/model.pkl` — the trained brain of the app.

---

### STEP 6 — (Optional) Add Google Maps API Key

Without API key → you manually type the distance in km. App still works!

To enable auto distance detection:
1. Go to https://console.cloud.google.com
2. Create a project → Enable "Distance Matrix API"
3. Create API Key
4. Open `app.py`, find line:
   ```python
   GOOGLE_MAPS_API_KEY = "YOUR_GOOGLE_MAPS_API_KEY"
   ```
5. Replace with your actual key

---

### STEP 7 — Run the Flask App
```
python app.py
```

You'll see:
```
* Running on http://127.0.0.1:5000
```

---

### STEP 8 — Open in Browser
Go to: http://127.0.0.1:5000

---

## 🧪 How to Test (Without Google Maps Key)

1. Leave "Restaurant" and "Delivery" fields empty
2. Enter distance manually: e.g. `5`
3. Prep time: `15`
4. Traffic: `High`
5. Click "Predict Delivery Time"
6. Result: ~52 minutes ✅

---

## 🔧 How the ML Model Works

| Input Feature    | Effect on Delivery Time |
|-----------------|------------------------|
| Distance (km)   | +3 min per km          |
| Prep Time (min) | Adds directly          |
| Traffic Level   | Low=+5, Med=+10, High=+15 |

Algorithm: **Linear Regression** (from scikit-learn)
Model Accuracy: **~97% R² score**

---

## ❓ Common Errors & Fixes

| Error | Fix |
|-------|-----|
| `ModuleNotFoundError: flask` | Run `pip install -r requirements.txt` |
| `FileNotFoundError: model.pkl` | Run `python model/train_model.py` |
| Port 5000 already in use | Change `app.run(port=5001)` in app.py |
| Google Maps returns error | Set API key or use manual distance |

---

## 📌 Technologies Used
- **Python** — Backend language
- **Flask** — Web framework
- **Scikit-learn** — ML library (Linear Regression)
- **NumPy** — Data handling
- **Google Maps Distance Matrix API** — Real-world distance
- **HTML + CSS + JavaScript** — Frontend UI
