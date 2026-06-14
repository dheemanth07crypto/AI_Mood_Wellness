from flask import Flask, render_template, request
import pickle
from recommendations import get_recommendation

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():

    name = request.form.get("name")
    age = request.form.get("age")

    sleep = int(request.form.get("sleep", 0))
    stress = int(request.form.get("stress", 0))
    energy = int(request.form.get("energy", 0))
    motivation = int(request.form.get("motivation", 0))
    anxiety = int(request.form.get("anxiety", 0))
    exercise = int(request.form.get("exercise", 0))
    social = int(request.form.get("social", 0))
    water = int(request.form.get("water", 0))
    workload = int(request.form.get("workload", 0))
    connection = int(request.form.get("connection", 0))

    mood = model.predict([[
        sleep,
        stress,
        energy,
        motivation,
        anxiety,
        exercise,
        social,
        water,
        workload,
        connection
    ]])[0]

    score = (
        sleep * 4 +
        energy * 4 +
        motivation * 4 +
        exercise * 3 +
        water * 2 +
        connection * 3 -
        stress * 2 -
        anxiety * 2 -
        workload
    )

    score = max(0, min(score, 100))

    recommendation = get_recommendation(mood)

    return render_template(
        "index.html",
        name=name,
        age=age,
        mood=mood,
        score=score,
        recommendation=recommendation,
        stress=stress,
        energy=energy
    )

if __name__ == "__main__":
    app.run(debug=True)