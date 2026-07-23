# Smart Crop Advisory System
# Mini Project
# Developed using Flask, Python, Scikit-Learn and Machine Learning

from flask import Flask, render_template, request
import pandas as pd
import pickle

app = Flask(__name__)

# Load dataset
data = pd.read_csv("dataset/crop_recommendation.csv")

model = pickle.load(open("crop_model.pkl", "rb"))

accuracy = 99.32


def soil_level(value):
    if value < 50:
        return "Low"
    elif value < 100:
        return "Medium"
    else:
        return "High"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/prefill")
def prefill():
    return render_template(
        "index.html",
        nitrogen=request.args.get("nitrogen"),
        phosphorus=request.args.get("phosphorus"),
        potassium=request.args.get("potassium"),
        temperature=request.args.get("temperature"),
        humidity=request.args.get("humidity"),
        ph=request.args.get("ph"),
        rainfall=request.args.get("rainfall")
    )


@app.route("/predict", methods=["POST"])
def predict():

    try:
        nitrogen = int(request.form["nitrogen"])
        phosphorus = int(request.form["phosphorus"])
        potassium = int(request.form["potassium"])
        temperature = float(request.form["temperature"])
        humidity = float(request.form["humidity"])
        ph = float(request.form["ph"])
        rainfall = float(request.form["rainfall"])
    except:
        return render_template("index.html", error="Please enter valid numeric values")

    if not (0 <= nitrogen <= 200):
        return render_template("index.html", error="Nitrogen must be between 0 and 200")

    if not (0 <= phosphorus <= 200):
        return render_template("index.html", error="Phosphorus must be between 0 and 200")

    if not (0 <= potassium <= 200):
        return render_template("index.html", error="Potassium must be between 0 and 200")

    if not (0 <= temperature <= 50):
        return render_template("index.html", error="Temperature must be between 0 and 50 °C")

    if not (0 <= humidity <= 100):
        return render_template("index.html", error="Humidity must be between 0 and 100 %")

    if not (0 <= ph <= 14):
        return render_template("index.html", error="pH must be between 0 and 14")

    if not (0 <= rainfall <= 500):
        return render_template("index.html", error="Rainfall must be between 0 and 500 mm")

    input_data = [[
        nitrogen,
        phosphorus,
        potassium,
        temperature,
        humidity,
        ph,
        rainfall
    ]]

    probs = model.predict_proba(input_data)[0]
    classes = model.classes_

    crop_probs = list(zip(classes, probs))
    crop_probs.sort(key=lambda x: x[1], reverse=True)

    top3 = [(c.title(), p) for c, p in crop_probs[:3]]

    predicted_crop = top3[0][0]
    confidence = round(top3[0][1] * 100, 2)

    image_file = predicted_crop.lower() + ".jpg"

    n_level = soil_level(nitrogen)
    p_level = soil_level(phosphorus)
    k_level = soil_level(potassium)

    fertilizer = []

    if n_level == "Low":
        fertilizer.append("Apply Nitrogen fertilizer (Urea)")

    if p_level == "Low":
        fertilizer.append("Apply Phosphorus fertilizer (DAP)")

    if k_level == "Low":
        fertilizer.append("Apply Potassium fertilizer (MOP)")

    if fertilizer == []:
        fertilizer.append("Soil nutrients appear balanced")

    reasons = []

    if humidity > 70:
        reasons.append("High humidity supports crop growth")

    if rainfall > 100:
        reasons.append("Adequate rainfall available")

    if 5.5 <= ph <= 7:
        reasons.append("Soil pH suitable for crop cultivation")

    if 20 <= temperature <= 35:
        reasons.append("Temperature favorable for crop growth")

    if reasons == []:
        reasons.append("Conditions match patterns learned from the dataset")

    return render_template(
        "result.html",
        prediction=predicted_crop,
        confidence=confidence,
        accuracy=accuracy,
        image_file=image_file,
        top3=top3,
        nitrogen=nitrogen,
        phosphorus=phosphorus,
        potassium=potassium,
        temperature=temperature,
        humidity=humidity,
        ph=ph,
        rainfall=rainfall,
        n_level=n_level,
        p_level=p_level,
        k_level=k_level,
        fertilizer=fertilizer,
        reasons=reasons
    )


if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0')
