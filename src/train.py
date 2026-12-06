import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


# 1. Charger le dataset
data = pd.read_csv("data/students.csv")


# 2. Définir les variables (features)
features = [
    "average_grade",
    "attendance_rate",
    "absences",
    "assignments_completed"
]

X = data[features]
y = data["success"]


# 3. Diviser les données en données d'entraînement et de test
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42,
    stratify=y
)


# 4. Créer le modèle
model = RandomForestClassifier(random_state=42)


# 5. Entraîner le modèle
model.fit(X_train, y_train)


# 6. Faire des prédictions
predictions = model.predict(X_test)


# 7. Évaluer le modèle
accuracy = accuracy_score(y_test, predictions)

print("Accuracy :", accuracy)