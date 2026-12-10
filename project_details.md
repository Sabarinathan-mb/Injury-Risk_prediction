# Project Details: Gym Injury Risk Predictor

## 1. Project Identity

### Project name
Gym Injury Risk Predictor

### Project type
End-to-end beginner-friendly machine learning web application

### Core stack
- Python
- Flask
- pandas
- scikit-learn
- numpy
- HTML
- Inline CSS

### Main goal
This project lets a user enter gym and recovery related information in a web form and receive a predicted injury risk level:
- `Low`
- `Medium`
- `High`

### Primary user
The current app is designed for beginner or non-technical users who want a simple form and a simple risk label.

### Current project philosophy
- Keep setup easy
- Keep the model understandable
- Keep the app beginner-friendly
- Use synthetic data instead of a real medical or sports dataset
- Prefer explainable heuristics in dataset generation over black-box data creation

## 2. High-Level Product Summary

The project has three major layers:

1. Data generation
- `generate_data.py` creates a synthetic labeled dataset called `gym_data.csv`

2. Model training
- `train_model.py` reads the CSV, encodes the text field `History of Injury`, trains a `RandomForestClassifier`, prints evaluation metrics, and saves the trained model to `injury_model.pkl`

3. Web application
- `app.py` serves a Flask web interface
- `templates/index.html` renders the UI
- A user submits 8 input fields
- The app loads the saved model, predicts a class, and shows the result with a color-coded badge

## 3. Problem Being Solved

The project tries to model a simplified version of gym injury risk using lifestyle and training variables:
- training load
- carbohydrate intake
- protein intake
- sleep
- age
- height
- weight
- previous injury history

The idea is not to produce a real medical diagnosis.

Instead, it is a practical ML demo that teaches:
- synthetic data generation
- feature-target relationships
- classification modeling
- model persistence with pickle
- Flask form handling
- template rendering
- simple frontend design

## 4. Current Repository Contents

### Source and runtime files
- `generate_data.py`
- `train_model.py`
- `app.py`
- `templates/index.html`
- `requirements.txt`
- `README.md`
- `gym_data.csv`
- `injury_model.pkl`

### Generated runtime/cache files
- `__pycache__/...`

### Important distinction
- `generate_data.py`, `train_model.py`, `app.py`, `templates/index.html`, `README.md`, and `requirements.txt` are source artifacts
- `gym_data.csv` and `injury_model.pkl` are generated artifacts
- `__pycache__` is not part of the logical project design

## 5. File-by-File Audit

### 5.1 `generate_data.py`

Purpose:
- Generates 1000 synthetic gym user records
- Encodes domain-inspired rules into a numeric risk score
- Converts that score into one of three labels
- Saves the final dataset to `gym_data.csv`

Main responsibilities:
- Set a reproducible seed with `random.seed(42)`
- Generate realistic values for the 8 features
- Use heuristics to build injury risk labels
- Save the dataset

Key implementation details:
- Number of rows: `1000`
- Output file: `gym_data.csv`
- Risk classes: `Low`, `Medium`, `High`
- Risk score thresholds:
  - `<= 2` => `Low`
  - `<= 5` => `Medium`
  - `> 5` => `High`

Helper functions:
- `score_to_risk_label(risk_score)`
- `clamp(value, minimum, maximum)`

Generation flow:
1. Generate age
2. Generate height
3. Generate a target BMI
4. Derive weight from BMI and height
5. Generate training hours
6. Estimate injury history probability
7. Generate sleep
8. Estimate carbs and protein relative to body weight and training
9. Apply scoring rules
10. Add a little random noise
11. Map score to final label
12. Save row

Important design choice:
- Protein and carbs are generated using grams-per-kilogram logic instead of raw random ranges
- This makes the synthetic data more realistic than the initial version of the project

### 5.2 `train_model.py`

Purpose:
- Reads the synthetic dataset
- Encodes the categorical injury history field
- Splits data into training and testing sets
- Trains a Random Forest classifier
- Prints evaluation metrics
- Saves the model to disk

Main responsibilities:
- Load `gym_data.csv`
- Map `Yes` -> `1` and `No` -> `0`
- Preserve exact feature ordering
- Train on 80 percent of the data
- Test on 20 percent of the data
- Save to `injury_model.pkl`

Key implementation details:
- Model class: `RandomForestClassifier`
- Estimator count: `200`
- `random_state=42`
- `stratify=y` is used during train-test split

Important feature ordering used in training:
1. `Hours of Training per week`
2. `Carbs Intake per day in grams`
3. `Protein Intake per day in grams`
4. `Sleep Duration per night in hours`
5. `Age in years`
6. `Height in cm`
7. `Weight in kg`
8. `History of Injury`

This order is critical because:
- the prediction route must supply values in the same semantic order
- mismatch here would produce incorrect predictions

### 5.3 `app.py`

Purpose:
- Runs the Flask app
- Serves the home page
- Accepts user form submissions
- Loads the model
- Predicts risk
- Sends the result back to the template

Main routes:
- `GET /`
- `POST /predict`

Main responsibilities:
- Initialize Flask
- Load `injury_model.pkl` during each prediction
- Convert form values into numeric types
- Encode injury history from text into numeric form
- Build a one-row pandas DataFrame with the exact feature names used during training
- Predict the class
- Pass result and form values back to the template

Utility logic:
- `get_result_color(prediction)`
  - `Low` -> green `#2e7d32`
  - `Medium` -> yellow `#f9a825`
  - `High` -> red `#c62828`

Notable implementation choice:
- The app uses a pandas DataFrame for prediction instead of a raw list
- This reduces feature-ordering mistakes and avoids sklearn warnings about unnamed inputs

### 5.4 `templates/index.html`

Purpose:
- Defines the frontend UI
- Collects the 8 user inputs
- Displays prediction results

Current design direction:
- Simpler modern layout
- Dark page background
- White content cards
- One large hero image
- One smaller side image
- Clear form layout
- Clear result section

Current page structure:
1. Hero section
2. Main form card
3. Optional result card
4. Side card with second image and reminders

Key UX choices:
- The UI explicitly explains that training input means total weekly hours
- Form values persist after prediction through `form_data`
- Result is rendered on the same page
- Result color communicates severity visually

External image usage:
- The template uses remote image URLs from Pexels
- This means the UI depends on internet availability in the browser at runtime

### 5.5 `requirements.txt`

Packages listed:
- `flask`
- `pandas`
- `scikit-learn`
- `numpy`

Observation:
- The dependencies are minimal and appropriate for this project
- Version pins are not used

Implication:
- Simpler for beginners
- Less reproducible across time than version-pinned dependencies

### 5.6 `README.md`

Purpose:
- Beginner setup guide
- Shows installation and run commands

Covers:
- package installation
- data generation
- model training
- app execution
- browser URL

Current strength:
- clear and simple

Current limitation:
- does not document internal heuristics, architecture, risks, or audit-level details
- this new `project_details.md` fills that gap

## 6. Functional Inputs and Outputs

### Input fields in the web form

1. `Hours of Training per week`
- numeric
- float-compatible

2. `Carbs Intake per day in grams`
- numeric
- float-compatible

3. `Protein Intake per day in grams`
- numeric
- float-compatible

4. `Sleep Duration per night in hours`
- numeric
- float-compatible

5. `Age in years`
- numeric
- integer in the app

6. `Height in cm`
- numeric
- float-compatible

7. `Weight in kg`
- numeric
- float-compatible

8. `History of Injury`
- categorical
- `Yes` or `No`

### Output
- one class label:
  - `Low`
  - `Medium`
  - `High`

### Output display behavior
- shown on same page after submit
- color-coded badge

## 7. Current Dataset Profile

The current generated dataset has these characteristics:

### Shape
- `1000` rows
- `9` columns total

### Columns
1. `Hours of Training per week`
2. `Carbs Intake per day in grams`
3. `Protein Intake per day in grams`
4. `Sleep Duration per night in hours`
5. `Age in years`
6. `Height in cm`
7. `Weight in kg`
8. `History of Injury`
9. `Injury Risk Level`

### Class balance
- `Medium`: `347`
- `Low`: `340`
- `High`: `313`

Interpretation:
- The dataset is fairly balanced
- This is a major improvement over the earlier skewed version of the project that was overly biased toward `High`

### Numeric feature ranges from the current CSV
- `Hours of Training per week`: min `1.0`, max `16.0`, mean `8.32`
- `Carbs Intake per day in grams`: min `120`, max `900`, mean `375.31`
- `Protein Intake per day in grams`: min `50`, max `260`, mean `127.26`
- `Sleep Duration per night in hours`: min `5.0`, max `9.5`, mean `7.14`
- `Age in years`: min `18`, max `60`, mean `39.14`
- `Height in cm`: min `150`, max `198`, mean `173.64`
- `Weight in kg`: min `42.4`, max `123.4`, mean `75.63`

### Text feature values
- `History of Injury`: `No`, `Yes`
- `Injury Risk Level`: `High`, `Low`, `Medium`

## 8. Synthetic Data Logic Audit

This section is critical because the model is only as good as the synthetic labeling logic.

### 8.1 Core modeling philosophy

The model does not learn from real injury events collected in the wild.

Instead:
- the dataset generator defines a synthetic world
- the model learns that synthetic world
- the app predicts based on the learned version of those rules

This means the true “brain” of the project is not just the Random Forest.
It is the combination of:
- feature generation logic
- risk scoring logic
- label threshold logic

### 8.2 Risk-increasing factors in the generator

Strong factors:
- previous injury history
- very low sleep
- very high training load
- low protein relative to body weight

Conditional factors:
- low carbohydrates relative to body weight and training load
- older age
- high or low BMI extremes
- high training plus poor sleep
- high training plus previous injury
- low protein plus low sleep

Risk-reducing factors:
- moderate training + good sleep + no injury history
- good fueling + good sleep + moderate/hard training

Noise:
- random noise in `[-1, 0, 0, 1]`

### 8.3 Why this design matters

This generator is trying to produce realistic *relationships*, not just realistic *ranges*.

Examples:
- `850` carbs is not treated as automatically risky by itself anymore
- low carb intake becomes more meaningful only when training load is high enough
- protein is evaluated relative to body weight, which is more realistic than raw grams alone

### 8.4 Strengths of the current data logic

- Better class balance than earlier versions
- Uses body-weight-relative nutrition logic
- Uses interaction effects instead of only isolated penalties
- Keeps moderate training from being treated as risky by default
- Accounts for previous injury as a strong predictor

### 8.5 Limitations of the current data logic

- Still heuristic, not evidence-calibrated to a real labeled population
- No gender or sex feature
- No exercise type feature
- No movement quality feature
- No recovery stress feature
- No training intensity feature
- No training experience feature
- No frequency feature separate from hours
- No acute vs chronic workload concept
- No direct injury type taxonomy

## 9. Current Model Audit

### Model type
`RandomForestClassifier`

### Saved model metadata
- model type: `RandomForestClassifier`
- `n_estimators`: `200`
- classes: `['High', 'Low', 'Medium']`
- `n_features_in_`: `8`

### Current evaluation from running `python train_model.py`

Accuracy:
- `0.83`

Classification report:

```text
              precision    recall  f1-score   support

        High       0.95      0.86      0.90        63
         Low       0.85      0.82      0.84        68
      Medium       0.73      0.81      0.77        69

    accuracy                           0.83       200
   macro avg       0.84      0.83      0.83       200
weighted avg       0.84      0.83      0.83       200
```

### Interpretation of current performance

Positive:
- good overall synthetic test performance
- balanced performance across all three classes
- no obvious catastrophic failure on any one class

Important caution:
- these metrics only measure consistency against the synthetic labels
- they do not prove real-world medical validity

### Current feature importance values
The saved model reports importances approximately as:
- `Hours of Training per week`: `0.2300`
- `Carbs Intake per day in grams`: `0.0924`
- `Protein Intake per day in grams`: `0.0821`
- `Sleep Duration per night in hours`: `0.2219`
- `Age in years`: `0.1055`
- `Height in cm`: `0.0675`
- `Weight in kg`: `0.0798`
- `History of Injury`: `0.1209`

Interpretation:
- training hours and sleep are the strongest learned features
- prior injury also matters significantly
- age and nutrition contribute
- height is comparatively weaker

## 10. End-to-End Runtime Flow

### Normal developer workflow
1. Install packages
2. Generate synthetic data
3. Train model
4. Run Flask app
5. Open browser and submit form

### Exact command flow

```bash
pip install -r requirements.txt
python generate_data.py
python train_model.py
python app.py
```

### User prediction flow
1. User opens `/`
2. Flask renders `index.html`
3. User enters 8 values
4. Form posts to `/predict`
5. Flask loads `injury_model.pkl`
6. Flask converts `History of Injury` into numeric form
7. Flask builds a one-row DataFrame
8. Random Forest predicts one of three classes
9. Flask maps class to color
10. Template re-renders with the result badge

## 11. UI/UX Audit

### Current UI strengths
- clean, readable layout
- beginner-friendly structure
- clear form field grouping
- color-coded result
- visual gym theme via hero and side images
- responsive behavior for smaller screens
- repeated clarification that training is weekly hours, not number of days

### Current UI limitations
- images are external, not bundled locally
- no client-side validation beyond HTML attributes
- no inline numeric examples for every field
- no loading state
- no “why this result” explanation
- no confidence or uncertainty messaging
- no accessibility audit has been performed
- no dark/light mode switch

### Current UI dependency risk
Because images are remote:
- if image URLs break, the page loses part of its visual design
- offline rendering is weaker

## 12. Current Prediction Behavior Notes

### Known corrected behavior
The project previously had unrealistic predictions because:
- synthetic data was too biased toward `High`
- nutrition ranges were too narrow
- heuristic penalties were too aggressive

This has already been improved.

Example from development:
- an input like moderate training, no previous injury, and otherwise reasonable values now predicts more realistically than earlier versions

### Important prediction caveat
The app predicts what the synthetic generator taught the model.

This means:
- the output is consistent with project logic
- the output is not a clinically validated injury risk assessment

## 13. Architectural Strengths

- Simple and easy to follow for beginners
- Good separation between data generation, training, and serving
- Consistent feature naming across data generation, training, and inference
- Model artifact is saved separately from source
- Web app is lightweight and easy to run locally
- Dataset generation is reproducible due to fixed random seed

## 14. Architectural Weaknesses and Risks

### 14.1 Synthetic-data dependence
The project has no real labeled injury dataset.

Risk:
- predictions may appear realistic but still not reflect real-world injury probabilities

### 14.2 Model reload on every prediction
`app.py` opens and loads `injury_model.pkl` on every POST.

Effect:
- simple and explicit
- slightly inefficient at runtime

Potential improvement:
- load the model once at app startup

### 14.3 No input validation beyond HTML constraints
The backend trusts form input types after conversion.

Risk:
- invalid or extreme values may raise exceptions or produce nonsensical predictions

Potential improvement:
- add server-side validation and friendly error messages

### 14.4 No exception handling around model file loading

Risk:
- if `injury_model.pkl` is missing, the app will crash on prediction

Potential improvement:
- add graceful error handling

### 14.5 No schema/version tracking for model artifacts

Risk:
- future feature changes could silently break compatibility between:
  - generator
  - model training
  - inference

Potential improvement:
- save model metadata alongside the pickle

### 14.6 No unit or integration tests

Risk:
- regressions are currently caught manually

Potential improvement:
- add basic automated tests

## 15. Domain Assumptions Built Into the Project

The project assumes:
- prior injury increases future risk
- lower sleep reduces recovery and increases risk
- more training hours can increase risk, especially when recovery is poor
- protein intake relative to body weight matters for recovery
- carbohydrate adequacy matters more when training load is meaningful
- age modestly affects recovery
- BMI extremes can correlate with physical stress

These assumptions are reasonable for a demo project but should not be treated as formal medical rules.

## 16. Current Audit Verdict

### Overall status
The project is coherent, functional, and internally aligned.

### What is working well
- end-to-end workflow works
- training and inference use the same feature semantics
- UI is clean and usable
- dataset is reasonably balanced
- model performance is solid against the synthetic labels

### What is most important to understand
This is best viewed as:
- a polished educational ML product prototype

It is not yet:
- a clinically trustworthy injury risk system

## 17. Recommendations for Future Improvements

### High-priority technical improvements
- Add backend input validation
- Add error handling if model file or dataset file is missing
- Add automated tests
- Pin dependency versions in `requirements.txt`
- Load the model once instead of on every prediction

### High-priority ML improvements
- Add feature engineering such as:
  - BMI
  - protein per kg
  - carbs per kg
  - training-to-sleep interaction
- save preprocessing logic explicitly if new engineered features are added
- compare Random Forest against:
  - Logistic Regression
  - XGBoost or LightGBM
  - Gradient Boosting

### High-priority product improvements
- Add “Why this result?” explanation
- Add field defaults or examples
- Add friendly validation text
- Add downloadable result summary

### High-priority realism improvements
- introduce training intensity
- introduce exercise type
- introduce training frequency
- introduce stress level
- introduce warm-up or mobility habits
- introduce training experience level
- introduce recent pain or soreness

## 18. Suggested Documentation Topics for Future AI Editing

An AI editing docs from this file should be able to generate:
- full architecture overview
- beginner tutorial
- advanced technical docs
- ML methodology section
- limitations section
- deployment guide
- FAQ
- troubleshooting guide
- contributor onboarding guide
- project roadmap

## 19. Suggested FAQ Seeds

### Is this a real medical tool?
No. It is an educational ML app using synthetic data and heuristic labels.

### Why can the model seem confident?
Because it is learning from synthetic labels that are internally consistent.

### Why is weekly training in hours instead of days?
Because total workload matters more than day count alone in this project’s design.

### Why are carbs and protein separate raw inputs?
Because the UI is simple, but the generator logic implicitly treats them in relation to body weight and training demands.

### Why is the model not using BMI directly?
BMI is used in the generator logic but not explicitly passed as a feature during training.
The model receives height and weight separately.

## 20. Potential Hidden Inconsistency to Note

One subtle design gap:
- the generator uses derived concepts like `BMI`, `protein_per_kg`, and `carbs_per_kg`
- the trained model does not explicitly receive those engineered features

What this means:
- the model must infer those relationships indirectly from height, weight, protein, carbs, and training values
- it still works, but explicit feature engineering could make the model more faithful to the generator logic

## 21. Sample Current Artifact Facts

### Generated dataset example characteristics
- broad age spread: `18` to `60`
- broad weight range: `42.4` to `123.4` kg
- broad carb range: `120` to `900` g
- broad protein range: `50` to `260` g

### Saved model characteristics
- multiclass classifier
- 8 input features
- 3 output classes
- 200 trees

## 22. Handoff Summary for Another AI

If another AI is asked to work on this project, the most important facts are:

1. This is a Flask + Random Forest injury-risk demo app using synthetic data
2. The real label logic lives in `generate_data.py`
3. The model is only as realistic as those synthetic rules
4. Training and inference depend on exact feature naming and ordering
5. Current class balance is reasonably healthy
6. Current reported model accuracy is about `0.83` on the synthetic test split
7. The UI is currently a simplified modern layout with two gym-themed remote images
8. The project is good for demos, tutorials, and portfolio use
9. The project is not medically validated
10. The best next improvements are validation, tests, explainability, and feature engineering

## 23. Final Audit Conclusion

This project is a successful educational machine learning web app with:
- a complete end-to-end flow
- improved synthetic-data realism
- a stable training pipeline
- a working Flask interface
- a usable and visually polished frontend

Its biggest strength is coherence:
- the problem idea, data generator, model, and UI all support the same simple product story

Its biggest limitation is realism:
- it is still a synthetic demonstration system rather than a real-world validated injury-risk predictor

For documentation, onboarding, AI-assisted editing, or future extensions, this file should be treated as the dense source-of-truth overview of the current project.
