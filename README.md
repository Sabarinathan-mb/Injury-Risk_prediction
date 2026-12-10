# Gym Injury Risk Predictor

This project is a simple end-to-end machine learning web app.
It creates synthetic gym data, trains a machine learning model, and opens a Flask website where a user can predict injury risk.

## Project Files

- `generate_data.py` creates 1000 rows of realistic synthetic gym-user data and saves it as `gym_data.csv`.
- `train_model.py` reads the CSV file, trains a Random Forest model, prints model results, and saves the trained model as `injury_model.pkl`.
- `app.py` runs a Flask website where the user enters fitness details and gets a risk prediction.
- `templates/index.html` is the web page shown by Flask.
- `requirements.txt` lists the Python packages you need to install.

## Step 1: Install Packages

Open a terminal in this project folder and run:

```bash
pip install -r requirements.txt
```

## Step 2: Generate the Data

Run this command to create the synthetic dataset:

```bash
python generate_data.py
```

This will create a file named `gym_data.csv`.

## Step 3: Train the Model

Run this command to train the machine learning model:

```bash
python train_model.py
```

This will:

- read `gym_data.csv`
- train a Random Forest Classifier
- print the accuracy score and classification report
- create a file named `injury_model.pkl`

## Step 4: Run the Web App

Start the Flask app with:

```bash
python app.py
```

## Step 5: Open Your Browser

After the Flask app starts, open this address in your browser:

```text
http://127.0.0.1:5000/
```

Fill in the form and click **Predict My Risk** to see the result.

## Commands in Order

Run these commands in this exact order:

```bash
pip install -r requirements.txt
python generate_data.py
python train_model.py
python app.py
```
