"""Run a Flask web app that predicts gym injury risk."""

# We import pickle so we can load the saved machine learning model from disk.
import pickle

# We import pandas so we can create a DataFrame with named columns for prediction.
import pandas as pd

# We import Flask tools to build the web app, receive form data, and show HTML pages.
from flask import Flask, render_template, request


# We create the Flask application object.
app = Flask(__name__)


# This helper function turns the text prediction into a badge color for the page.
def get_result_color(prediction):
    # Low risk should appear green.
    if prediction == "Low":
        return "#2e7d32"

    # Medium risk should appear yellow or amber.
    if prediction == "Medium":
        return "#f9a825"

    # High risk should appear red.
    return "#c62828"


# This route handles the home page and shows the empty form when the user first visits the site.
@app.route("/", methods=["GET"])
def home():
    # We render the HTML page with no prediction yet.
    return render_template("index.html", prediction=None, result_color=None, form_data={})


# This route handles the form submission and makes a prediction.
@app.route("/predict", methods=["POST"])
def predict():
    # We load the trained model each time the form is submitted, just like the project asked.
    with open("injury_model.pkl", "rb") as model_file:
        # We read the saved model into memory so we can use it for prediction.
        model = pickle.load(model_file)

    # We collect the submitted form values and convert them into the correct numeric types.
    hours_training = float(request.form["hours_training"])
    carbs_intake = float(request.form["carbs_intake"])
    protein_intake = float(request.form["protein_intake"])
    sleep_duration = float(request.form["sleep_duration"])
    age = int(request.form["age"])
    height = float(request.form["height"])
    weight = float(request.form["weight"])
    injury_history_text = request.form["injury_history"]

    # We encode the dropdown value into a number that matches the training step.
    injury_history_value = 1 if injury_history_text == "Yes" else 0

    # We build a one-row DataFrame in the exact same column order used during model training.
    features = pd.DataFrame(
        [
            {
                "Hours of Training per week": hours_training,
                "Carbs Intake per day in grams": carbs_intake,
                "Protein Intake per day in grams": protein_intake,
                "Sleep Duration per night in hours": sleep_duration,
                "Age in years": age,
                "Height in cm": height,
                "Weight in kg": weight,
                "History of Injury": injury_history_value,
            }
        ]
    )

    # We ask the model to predict the injury risk for the submitted user data.
    prediction = model.predict(features)[0]

    # We choose the matching color for the prediction badge.
    result_color = get_result_color(prediction)

    # We save the form values so the page can refill them after submission.
    form_data = {
        "hours_training": request.form["hours_training"],
        "carbs_intake": request.form["carbs_intake"],
        "protein_intake": request.form["protein_intake"],
        "sleep_duration": request.form["sleep_duration"],
        "age": request.form["age"],
        "height": request.form["height"],
        "weight": request.form["weight"],
        "injury_history": injury_history_text,
    }

    # We render the same page again, now including the prediction result and saved form values.
    return render_template(
        "index.html",
        prediction=prediction,
        result_color=result_color,
        form_data=form_data,
    )


# This block runs the Flask development server only when we execute app.py directly.
if __name__ == "__main__":
    # We start the server in debug mode so beginner developers can see helpful error messages.
    app.run(debug=True)
