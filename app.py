"""
app.py  –  Flask Backend for Food Delivery Time Predictor
Uses OpenCage API for free distance calculation (No card needed!)
"""

from flask import Flask, render_template, request, jsonify
import pickle, os, numpy as np, requests, math

app = Flask(__name__)

# ── Load ML Model ─────────────────────────────────────────────
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model", "model.pkl")
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

# ── Paste YOUR OpenCage API Key here ──────────────────────────
OPENCAGE_API_KEY = "5e797507207e4862a8a984b78928cfb2"

TRAFFIC_MAP = {"low": 1, "medium": 2, "high": 3}


def get_coordinates(place):
    """Get latitude & longitude for a place name using OpenCage."""
    url = "https://api.opencagedata.com/geocode/v1/json"
    params = {
        "q":   place,
        "key": OPENCAGE_API_KEY,
        "limit": 1,
    }
    try:
        resp = requests.get(url, params=params, timeout=5)
        data = resp.json()
        if data["results"]:
            loc = data["results"][0]["geometry"]
            return loc["lat"], loc["lng"]
    except Exception:
        pass
    return None, None


def haversine(lat1, lon1, lat2, lon2):
    """Calculate distance in km between two coordinates."""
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

    # Try OpenCage API first
    if restaurant and delivery:
        lat1, lon1 = get_coordinates(restaurant)
        lat2, lon2 = get_coordinates(delivery)
        if lat1 and lat2:
            distance = haversine(lat1, lon1, lat2, lon2)
            source   = "OpenCage API ✅"

    # Fallback to manual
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
    app.run(debug=True)




