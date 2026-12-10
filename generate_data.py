
# We import Python's random module so we can create varied but believable fake data.
import random

# We import pandas so we can store our generated rows in a table and save them as a CSV file.
import pandas as pd


# We fix the random seed so the generated dataset is reproducible.
random.seed(42)

# We choose how many fake gym users we want to generate.
NUM_ROWS = 1000

# We create an empty list that will hold one dictionary for each synthetic gym user.
rows = []


# This helper function turns a numeric score into the final text risk label.
def score_to_risk_label(risk_score):
    # A very small score becomes "Low".
    if risk_score <= 2:
        return "Low"

    # A middle score becomes "Medium".
    if risk_score <= 5:
        return "Medium"

    # Anything higher becomes "High".
    return "High"


# This helper function keeps a value inside a chosen minimum and maximum.
def clamp(value, minimum, maximum):
    # We return the value, unless it goes below the minimum or above the maximum.
    return max(minimum, min(value, maximum))


# We loop 1000 times so we can create 1000 synthetic gym-user records.
for _ in range(NUM_ROWS):
    # We generate age first because it slightly affects realistic recovery and injury patterns.
    age = random.randint(18, 60)

    # We generate height in centimeters.
    height = random.randint(150, 198)

    # We generate a realistic BMI first so the final height and weight match each other better.
    bmi_target = random.uniform(18.5, 31.5)

    # We calculate weight from BMI and height.
    weight = round(bmi_target * ((height / 100) ** 2), 1)

    # We generate weekly training hours for a gym user.
    training_hours = round(random.uniform(1, 16), 1)

    # People who train harder, are older, or have higher BMI can be a bit more likely to report past injury.
    injury_probability = 0.10
    injury_probability += 0.10 if training_hours >= 10 else 0
    injury_probability += 0.08 if age >= 40 else 0
    injury_probability += 0.06 if bmi_target >= 29 else 0

    # We assign injury history using the probability we just calculated.
    injury_history = "Yes" if random.random() < injury_probability else "No"

    # We generate nightly sleep duration.
    sleep_duration = round(random.uniform(5.0, 9.5), 1)

    # Older adults sometimes average slightly less sleep, so we shift it down a little.
    if age >= 45:
        sleep_duration = round(max(5.0, sleep_duration - random.uniform(0, 0.4)), 1)

    # We estimate carbs per kilogram based on training load, because carb needs rise with activity.
    if training_hours < 4:
        carb_factor = random.uniform(2.5, 4.5)
    elif training_hours < 8:
        carb_factor = random.uniform(3.0, 5.5)
    elif training_hours < 12:
        carb_factor = random.uniform(4.0, 6.5)
    else:
        carb_factor = random.uniform(4.5, 7.5)

    # We estimate protein per kilogram based on training load too.
    if training_hours < 4:
        protein_factor = random.uniform(1.0, 1.6)
    elif training_hours < 8:
        protein_factor = random.uniform(1.2, 1.9)
    elif training_hours < 12:
        protein_factor = random.uniform(1.4, 2.1)
    else:
        protein_factor = random.uniform(1.5, 2.3)

    # We create the daily carb intake and add a little noise so the data feels less robotic.
    carbs_intake = int(weight * carb_factor + random.uniform(-20, 20))

    # We create the daily protein intake and add a little noise too.
    protein_intake = int(weight * protein_factor + random.uniform(-10, 10))

    # A small number of users will intentionally eat very high carbs during heavy training phases.
    if random.random() < 0.05:
        carbs_intake = int(weight * random.uniform(7.5, 10.5))

    # A small number of users will intentionally eat unusually high protein as well.
    if random.random() < 0.05:
        protein_intake = int(weight * random.uniform(2.2, 2.8))

    # We clamp carbs to a broad but believable range.
    carbs_intake = clamp(carbs_intake, 120, 900)

    # We clamp protein to a broad but believable range.
    protein_intake = clamp(protein_intake, 50, 260)

    # We calculate BMI from the final height and weight.
    bmi = weight / ((height / 100) ** 2)

    # We convert raw grams into grams per kilogram, which is more meaningful for sports nutrition.
    protein_per_kg = protein_intake / weight
    carbs_per_kg = carbs_intake / weight

    # We start the risk score at zero.
    risk_score = 0

    # Previous injury is one of the strongest repeated-risk signals, so we give it a strong penalty.
    if injury_history == "Yes":
        risk_score += 3

    # Training load matters, but moderate weekly training is not risky by itself.
    if training_hours >= 14:
        risk_score += 3
    elif training_hours >= 10:
        risk_score += 2
    elif training_hours >= 8:
        risk_score += 1

    # Sleeping below about 7 hours can reduce recovery, and very low sleep is worse.
    if sleep_duration < 5.5:
        risk_score += 3
    elif sleep_duration < 6.5:
        risk_score += 2
    elif sleep_duration < 7.0:
        risk_score += 1

    # Protein intake matters for recovery, and we judge it relative to body weight.
    # Around 1.2 g/kg/day and above is often treated as an adequate range for active people.
    if protein_per_kg < 0.9:
        risk_score += 3
    elif protein_per_kg < 1.2:
        risk_score += 2

    # Carbs mainly matter when training load is meaningful, so we only penalize low carbs in that context.
    if training_hours >= 10 and carbs_per_kg < 4.0:
        risk_score += 2
    elif training_hours >= 6 and carbs_per_kg < 3.0:
        risk_score += 2
    elif training_hours >= 4 and carbs_per_kg < 2.5:
        risk_score += 1

    # Age can modestly affect recovery speed, so we make it a smaller factor.
    if age >= 50:
        risk_score += 2
    elif age >= 35:
        risk_score += 1

    # Very low or very high BMI can add some physical stress, but this is weaker than sleep and injury history.
    if bmi < 18.5 or bmi >= 32:
        risk_score += 2
    elif bmi >= 29:
        risk_score += 1

    # Hard training plus poor sleep is more concerning than either factor alone.
    if training_hours >= 10 and sleep_duration < 7:
        risk_score += 2

    # Hard training after a previous injury can increase reinjury concern.
    if training_hours >= 8 and injury_history == "Yes":
        risk_score += 2

    # Low protein plus low sleep can also limit recovery.
    if protein_per_kg < 1.2 and sleep_duration < 6.5:
        risk_score += 1

    # Moderate training with good sleep and no injury history should slightly reduce risk.
    if 3 <= training_hours <= 8 and sleep_duration >= 7 and injury_history == "No":
        risk_score -= 1

    # Good fueling and strong recovery around moderate or hard training should slightly reduce risk too.
    if 5 <= training_hours <= 10 and sleep_duration >= 7.5 and protein_per_kg >= 1.4 and carbs_per_kg >= 3.5:
        risk_score -= 1

    # We add a tiny amount of noise so the model does not memorize perfectly sharp fake rules.
    risk_score += random.choice([-1, 0, 0, 1])

    # We stop the score from dropping below zero.
    risk_score = max(risk_score, 0)

    # We turn the numeric score into one of the three class labels.
    injury_risk_level = score_to_risk_label(risk_score)

    # We store one complete row of feature values plus the target label.
    rows.append(
        {
            "Hours of Training per week": training_hours,
            "Carbs Intake per day in grams": carbs_intake,
            "Protein Intake per day in grams": protein_intake,
            "Sleep Duration per night in hours": sleep_duration,
            "Age in years": age,
            "Height in cm": height,
            "Weight in kg": weight,
            "History of Injury": injury_history,
            "Injury Risk Level": injury_risk_level,
        }
    )


# We convert the full list of dictionaries into a pandas DataFrame table.
gym_data = pd.DataFrame(rows)

# We save the table to a CSV file and skip the row numbers using index=False.
gym_data.to_csv("gym_data.csv", index=False)

# We print a friendly success message so the user knows the file was created.
print("Synthetic dataset created successfully as gym_data.csv")
