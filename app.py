from flask import Flask, render_template, request, jsonify
import os, numpy as np, requests, math, pickle
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

app = Flask(__name__)

# ── Train model on startup if pkl not found ───────────────────
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model", "model.pkl")

def train_and_save():
    np.random.seed(42)
    n = 500
    distance  = np.random.uniform(0.5, 20, n)
    prep_time = np.random.uniform(5, 40, n)
    traffic   = np.random.choice([1, 2, 3], n)
    delivery_time = (
        distance * 3 + prep_time + traffic * 5
        + np.random.normal(0, 3, n)
    )
    delivery_time = np.clip(delivery_time, 5, None)
    X = np.column_stack([distance, prep_time, traffic])
    y = delivery_time
    model = LinearRegression()
    model.fit(X, y)
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)
    return model

# Load or train model
try:
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
except:
    model = train_and_save()

# ── OpenCage API Key ──────────────────────────────────────────
OPENCAGE_API_KEY = "5e797507207e4862a8a984b78928cfb2"
TRAFFIC_MAP = {"low": 1, "medium": 2, "high": 3}


def get_coordinates(place):
    url = "https://api.opencagedata.com/geocode/v1/json"
    params = {"q": place, "key": OPENCAGE_API_KEY, "limit": 1}
    try:
        resp = requests.get(url, params=params, timeout=5)
        data = resp.json()
        if data["results"]:
            loc = data["results"][0]["geometry"]
            return loc["lat"], loc["lng"]
    except:
        pass
    return None, None


def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat/2)**2 +
         math.cos(math.radians(lat1)) *
         math.cos(math.radians(lat2)) *
         math.sin(dlon/2)**2)
    return round(R * 2 * math.atan2(math.sqrt(a), math.sqrt(1-a)), 2)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data        = request.get_json()
    restaurant  = data.get("restaurant", "")
    delivery    = data.get("delivery", "")
    prep_time   = float(data.get("prep_time", 15))
    traffic     = data.get("traffic", "medium").lower()
    manual_dist = data.get("manual_distance")

    traffic_num = TRAFFIC_MAP.get(traffic, 2)
    distance    = None
    source      = "Manual Entry"

    if restaurant and delivery:
        lat1, lon1 = get_coordinates(restaurant)
        lat2, lon2 = get_coordinates(delivery)
        if lat1 and lat2:
            distance = haversine(lat1, lon1, lat2, lon2)
            source   = "OpenCage API ✅"

    if distance is None:
        if manual_dist:
            distance = float(manual_dist)
            source   = "Manual Entry"
        else:
            return jsonify({
                "error": "Could not get distance. Please enter manually."
            }), 400

    features          = np.array([[distance, prep_time, traffic_num]])
    predicted_minutes = max(5, round(model.predict(features)[0]))

    return jsonify({
        "distance":          distance,
        "distance_source":   source,
        "prep_time":         prep_time,
        "traffic":           traffic.capitalize(),
        "predicted_minutes": predicted_minutes,
    })


if __name__ == "__main__":
    app.run(debug=False)
