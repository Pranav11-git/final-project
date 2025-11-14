from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np

app = Flask(__name__)
CORS(app)

# ------------------------------
# Simple Rule-Based Model (Prototype)
# ------------------------------
def predict_category(attendance, test_avg, homework_score, class_participation):
    score = (attendance + test_avg + homework_score + class_participation) / 4

    if score < 55:
        return {
            "category": "Slow Learner",
            "score": round(score, 2),
            "suggestion": "Provide extra tutoring, visuals, practice worksheets, and 1-to-1 sessions."
        }
    elif score < 75:
        return {
            "category": "Average Learner",
            "score": round(score, 2),
            "suggestion": "Encourage consistent practice, group-study and small quizzes."
        }
    else:
        return {
            "category": "Fast Learner",
            "score": round(score, 2),
            "suggestion": "Give advanced problems, leadership tasks, and creative projects."
        }


# ------------------------------
# API Endpoint
# ------------------------------
@app.route('/predict', methods=['POST'])
def predict():
    data = request.json

    attendance = float(data.get('attendance', 0))
    test_avg = float(data.get('test_avg', 0))
    homework_score = float(data.get('homework_score', 0))
    class_participation = float(data.get('class_participation', 0))

    result = predict_category(attendance, test_avg, homework_score, class_participation)

    return jsonify({
        "status": "success",
        "result": result
    })


# ------------------------------
# Run Server
# ------------------------------
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)