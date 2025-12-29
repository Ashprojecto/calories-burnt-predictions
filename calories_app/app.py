from flask import Flask,request,render_template
import joblib
import numpy as np
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model", "calories_model.pkl")

model = joblib.load(MODEL_PATH)

@app.route("/",methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/predict",methods=["POST"])
def predict():
     try:
        age = int(request.form["age"])
        height = float(request.form["height"])
        weight = float(request.form["weight"])
        duration = float(request.form["duration"])
        heart_rate = float(request.form["heart_rate"])
        body_temp = float(request.form["body_temp"])
        gender = int(request.form["gender"])  # ONLY 0 or 1

        input_data = np.array([[ 
            age, height, weight, duration,
            heart_rate, body_temp, gender
        ]])

        prediction = model.predict(input_data)[0]

        return render_template(
            "index.html",
            prediction=round(prediction, 2)
        )
     except Exception as e:
         return str(e)

if __name__ == "__main__":
    app.run(debug=True)
