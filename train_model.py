import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error
import joblib

data = {
    "study_hours": [1,2,3,4,5,6,7,8,9,10,2.5,3.5,4.5,5.5,6.5,7.5,8.5],
    "attendance": [50,55,60,65,70,75,80,85,90,95,58,63,68,73,78,83,88],
    "previous_marks": [35,40,45,50,55,60,65,70,75,80,42,47,52,57,62,67,72],
    "final_marks": [38,43,48,53,59,64,70,76,82,88,45,50,56,61,67,73,79]
}

df = pd.DataFrame(data)

X = df[["study_hours", "attendance", "previous_marks"]]
y = df["final_marks"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Model Training Completed")
print("R2 Score:", round(r2_score(y_test, predictions), 2))
print("Mean Absolute Error:", round(mean_absolute_error(y_test, predictions), 2))

joblib.dump(model, "student_model.pkl")
print("Model saved as student_model.pkl")
