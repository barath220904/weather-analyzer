from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

API_KEY = "039291fbdfe917a445c064447b9638e5"  # Your OpenWeatherMap API key

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/weather", methods=["POST"])
def get_weather():
    data = request.json
    lat = data.get("lat")
    lon = data.get("lon")
    city = data.get("city")

    if lat and lon:
        url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    elif city:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    else:
        return jsonify({"error": "No location provided"}), 400

    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        weather = {
            "location": data["name"],
            "temperature": data["main"]["temp"],
            "description": data["weather"][0]["description"].capitalize(),
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"]
        }
        return jsonify(weather)
    else:
        return jsonify({"error": "Unable to fetch weather data"}), 500

if __name__ == "__main__":
    app.run(debug=True)
