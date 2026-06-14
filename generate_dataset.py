import pandas as pd
import random

moods = ["Happy", "Neutral", "Sad", "Stressed", "Anxious"]

data = []

for i in range(100):

    sleep = random.randint(2, 10)
    stress = random.randint(1, 10)
    energy = random.randint(1, 10)
    motivation = random.randint(1, 10)
    anxiety = random.randint(1, 10)
    exercise = random.randint(1, 10)
    social = random.randint(1, 10)
    water = random.randint(1, 10)
    workload = random.randint(1, 10)
    connection = random.randint(1, 10)

    score = (
        sleep + energy + motivation +
        exercise + water + connection -
        stress - anxiety - workload
    )

    if score >= 25:
        mood = "Happy"
    elif score >= 15:
        mood = "Neutral"
    elif score >= 5:
        mood = "Sad"
    elif score >= -5:
        mood = "Stressed"
    else:
        mood = "Anxious"

    data.append([
        sleep, stress, energy, motivation,
        anxiety, exercise, social,
        water, workload, connection,
        mood
    ])

df = pd.DataFrame(data, columns=[
    "sleep",
    "stress",
    "energy",
    "motivation",
    "anxiety",
    "exercise",
    "social",
    "water",
    "workload",
    "connection",
    "mood"
])

df.to_csv("dataset.csv", index=False)

print("100 records generated successfully!")