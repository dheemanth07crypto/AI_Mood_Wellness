import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import pickle

data = pd.read_csv("dataset.csv")

X = data[[
    "sleep",
    "stress",
    "energy",
    "motivation",
    "anxiety",
    "exercise",
    "social",
    "water",
    "workload",
    "connection"
]]

y = data["mood"]

model = DecisionTreeClassifier(max_depth=5)

model.fit(X, y)

pickle.dump(model, open("model.pkl", "wb"))

print("Model trained successfully!")