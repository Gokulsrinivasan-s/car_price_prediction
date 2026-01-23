from flask import Flask, request, render_template
import joblib
import numpy as np

app = Flask(__name__)

# Load trained model & encoders
model = joblib.load("price_prediction.pkl")
encoders = joblib.load("label_encoders.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    # Numerical features
    year = int(request.form["Year"])
    engine_size = float(request.form["Engine_Size"])
    mileage = float(request.form["Mileage"])
    doors = int(request.form["Doors"])
    owner_count = int(request.form["Owner_Count"])

    # Categorical features - encode using saved LabelEncoders
    brand = encoders["Brand"].transform([request.form["Brand"]])[0]
    model_car = encoders["Model"].transform([request.form["Model"]])[0]
    fuel_type = encoders["Fuel_Type"].transform([request.form["Fuel_Type"]])[0]
    transmission = encoders["Transmission"].transform([request.form["Transmission"]])[0]

    # Arrange input as model trained
    input_data = np.array([[
        brand, model_car, year, engine_size, fuel_type, transmission,
        mileage, doors, owner_count
    ]])

    # Prediction
    prediction = model.predict(input_data)[0]

    return render_template("index.html", prediction_text=f"Predicted Car Price: ₹{prediction:,.2f}")

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
