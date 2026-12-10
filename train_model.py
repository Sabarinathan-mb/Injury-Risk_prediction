"""Train a Random Forest model to predict gym injury risk."""

# We import pickle so we can save our trained model to a file.
import pickle

# We import pandas so we can read the CSV dataset into a table.
import pandas as pd

# We import RandomForestClassifier, which is the machine learning model we want to use.
from sklearn.ensemble import RandomForestClassifier

# We import metrics so we can measure how well the model performs.
from sklearn.metrics import accuracy_score, classification_report

# We import train_test_split so we can divide the data into training and testing parts.
from sklearn.model_selection import train_test_split


# We load the CSV file created by generate_data.py.
data = pd.read_csv("gym_data.csv")

# We convert "Yes" and "No" into numbers because the model learns from numbers, not words.
data["History of Injury"] = data["History of Injury"].map({"Yes": 1, "No": 0})

# We build the input feature table X using the exact same feature order we will use in the Flask app.
X = data[
    [
        "Hours of Training per week",
        "Carbs Intake per day in grams",
        "Protein Intake per day in grams",
        "Sleep Duration per night in hours",
        "Age in years",
        "Height in cm",
        "Weight in kg",
        "History of Injury",
    ]
]

# We store the target labels in y, which is what the model will try to predict.
y = data["Injury Risk Level"]

# We split the dataset into 80% training data and 20% testing data.
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y,
)

# We create the Random Forest model with a fixed random state for repeatable results.
model = RandomForestClassifier(n_estimators=200, random_state=42)

# We train the model by showing it the training inputs and the correct answers.
model.fit(X_train, y_train)

# We ask the trained model to make predictions on the test data it has not seen before.
y_pred = model.predict(X_test)

# We calculate the accuracy, which is the percent of test examples predicted correctly.
accuracy = accuracy_score(y_test, y_pred)

# We print the accuracy so the user can see a simple performance score.
print(f"Accuracy: {accuracy:.2f}")

# We print a more detailed report that shows precision, recall, and f1-score for each class.
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# We open a new file in binary write mode so we can save the trained model.
with open("injury_model.pkl", "wb") as model_file:
    # We dump the trained model into the file so the Flask app can load it later.
    pickle.dump(model, model_file)

# We print a success message so the user knows the model file was saved.
print("Model saved successfully as injury_model.pkl")
