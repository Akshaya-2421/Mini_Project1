
from flask import Flask, render_template, request
import pickle
import numpy as np
import pandas as pd

app = Flask(__name__)

# Load trained model
with open("Mini_Project.pkl", "rb") as f:
    model = pickle.load(f)


# Feature names
columns = [
    "bedrooms",
    "bathrooms",
    "sqft_living",
    "sqft_lot",
    "floors",
    "waterfront",
    "view",
    "condition",
    "sqft_above",
    "sqft_basement",
    "yr_built",
    "yr_renovated",
    "city",
    "country"
]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:

        # Get numerical inputs

        bedrooms = float(request.form["bedrooms"])
        bathrooms = float(request.form["bathrooms"])
        sqft_living = float(request.form["sqft_living"])
        sqft_lot = float(request.form["sqft_lot"])
        floors = float(request.form["floors"])
        waterfront = float(request.form["waterfront"])
        view = float(request.form["view"])
        condition = float(request.form["condition"])
        sqft_above = float(request.form["sqft_above"])
        sqft_basement = float(request.form["sqft_basement"])
        yr_built = float(request.form["yr_built"])
        yr_renovated = float(request.form["yr_renovated"])

        # Get encoded categorical inputs

        city = int(request.form["city"])
        country = int(request.form["country"])

        # Create input DataFrame

        input_data = pd.DataFrame([[
            bedrooms,
            bathrooms,
            sqft_living,
            sqft_lot,
            floors,
            waterfront,
            view,
            condition,
            sqft_above,
            sqft_basement,
            yr_built,
            yr_renovated,
            city,
            country
        ]], columns=columns)

        print("Input Data:")
        print(input_data)

        # Predict

        prediction = model.predict(input_data)

        print("Prediction:", prediction)

        # Convert NumPy array to scalar

        result = float(np.asarray(prediction).ravel()[0])

        prediction_text = (
            f"Predicted Price: ${result:,.2f}"
        )

        return render_template(
            "index.html",
            prediction_text=prediction_text
        )

    except Exception as e:

        print("Prediction Error:", str(e))

        return render_template(
            "index.html",
            error_text=str(e)
        )


if __name__ == "__main__":
    app.run(debug=True)
