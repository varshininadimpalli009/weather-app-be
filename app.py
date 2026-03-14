from flask import Flask, request, jsonify
from flask_cors import CORS
from services.weather_service import get_weather_data # Updated name from previous step

# 1. DEFINE the app first
app = Flask(__name__)

# 2. Setup CORS
CORS(app, resources={r"/*": {"origins": "*"}})

# 3. NOW you can use @app.route
@app.route("/api/weather")
def weather():
    city = request.args.get("city")
    if not city:
        return jsonify({"error": "City parameter missing"}), 400

    # Call the service that returns current + forecast data
    weather_data = get_weather_data(city)

    if not weather_data:
        return jsonify({"error": "City not found"}), 404

    return jsonify(weather_data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)