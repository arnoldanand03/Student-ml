CREATE TABLE IF NOT EXISTS predictions (
    id SERIAL PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    study_hours NUMERIC(5,2) NOT NULL,
    attendance NUMERIC(5,2) NOT NULL,
    previous_marks NUMERIC(5,2) NOT NULL,
    predicted_marks NUMERIC(5,2) NOT NULL,
    result_status VARCHAR(20) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
