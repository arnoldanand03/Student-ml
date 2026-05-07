from flask import Flask, render_template, request
from db import get_connection
import joblib
import os
import warnings

warnings.filterwarnings("ignore", category=UserWarning)

app = Flask(__name__)

MODEL_PATH = "student_model.pkl"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("student_model.pkl not found. Run: python train_model.py")

model = joblib.load(MODEL_PATH)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    student_name = request.form["student_name"]
    study_hours = float(request.form["study_hours"])
    attendance = float(request.form["attendance"])
    previous_marks = float(request.form["previous_marks"])

    predicted_marks = model.predict([[study_hours, attendance, previous_marks]])[0]
    predicted_marks = float(round(max(0, min(100, predicted_marks)), 2))
    result_status = "Pass" if predicted_marks >= 40 else "Fail"

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO predictions
        (student_name, study_hours, attendance, previous_marks, predicted_marks, result_status)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (student_name, study_hours, attendance, previous_marks, predicted_marks, result_status))
    conn.commit()
    cur.close()
    conn.close()

    return render_template(
        "result.html",
        student_name=student_name,
        predicted_marks=predicted_marks,
        result_status=result_status
    )

@app.route("/records")
def records():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT student_name, study_hours, attendance, previous_marks,
               predicted_marks, result_status, created_at
        FROM predictions
        ORDER BY id DESC
    """)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return render_template("records.html", rows=rows)

if __name__ == "__main__":
    app.run(debug=True)
