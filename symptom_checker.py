import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Dummy dataset
data = {
    "fever": [1, 0, 1, 0],
    "cough": [1, 1, 0, 0],
    "acidity": [0, 0, 1, 1],
    "disease": ["Flu", "Cold", "Acidity", "Healthy"]
}
df = pd.DataFrame(data)

X = df[["fever", "cough", "acidity"]]
y = df["disease"]

model = DecisionTreeClassifier()
model.fit(X, y)

def predict_disease(symptoms: dict):
    input_data = [[
        symptoms.get("fever", 0),
        symptoms.get("cough", 0),
        symptoms.get("acidity", 0)
    ]]
    return model.predict(input_data)[0]
