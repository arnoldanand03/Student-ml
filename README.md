# Student Performance Prediction System

Internship domain project for Python with Machine Learning.

## Project Title
Student Performance Prediction System using Machine Learning

## Technologies Used
- Python
- Flask
- Machine Learning
- Scikit-learn
- PostgreSQL
- pgAdmin
- HTML/CSS

## Features
- Predicts student final marks using study hours, attendance, and previous marks.
- Stores prediction details in PostgreSQL.
- Shows all prediction records in web page.
- Suitable for internship report screenshots.

## Run Steps
1. Create PostgreSQL database named student_ml_db.
2. Run schema.sql in pgAdmin Query Tool.
3. Copy .env.example to .env and add your PostgreSQL password.
4. Install packages:
   pip install -r requirements.txt
5. Train model:
   python train_model.py
6. Run project:
   python app.py
7. Open browser:
   http://127.0.0.1:5000
