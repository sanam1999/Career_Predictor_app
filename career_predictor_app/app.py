from flask import Flask, request, render_template, jsonify # type: ignore
import pandas as pd # type: ignore
import joblib # type: ignore

app = Flask(__name__)

# Load the model and label encoder
model = joblib.load("career_model.pkl")
label_encoder = joblib.load("label_encoder.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        if data['Field_of_Study'] == "":
            return jsonify({"error": "required Field_of_Study"}), 400

        input_data = pd.DataFrame([{
            'Age': float(data['Age']),
            'Gender': data['Gender'].capitalize(),
            'High_School_GPA': float(data['High_School_GPA']),
            'University_Ranking': float(data['University_Ranking']),
            'University_GPA': float(data['University_GPA']),
            'Field_of_Study': data['Field_of_Study'].title(),
            'Internships_Completed': int(data['Internships_Completed']),
            'Projects_Completed': int(data['Projects_Completed']),
            'Certifications': int(data['Certifications']),
            'Soft_Skills_Score': float(data['Soft_Skills_Score']),
            'Starting_Salary': float(data['Starting_Salary'])
        }])

        prediction = model.predict(input_data)
        predicted_label = label_encoder.inverse_transform(prediction)[0]
        confidence = round(float(model.predict_proba(input_data).max()), 100)

        return jsonify({
            "prediction": predicted_label,
            "confidence": f"{confidence * 100:.1f}%"
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True)
