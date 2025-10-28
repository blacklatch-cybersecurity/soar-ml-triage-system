from flask import Flask, request, jsonify
import joblib
import pandas as pd
from soar_actions import respond_to_threat

app = Flask(__name__)
model = joblib.load('soar_model.pkl')
@app.route('/')
def home():
    return "🚀 SOAR ML API is Running — use POST /analyze to test alerts."
 
@app.route('/analyze', methods=['POST'])
def analyze_alert():
    data = request.json
    df = pd.DataFrame([data])
    df['severity'] = df['severity'].map({'low':0, 'medium':1, 'high':2})
    prediction = model.predict(df[['severity', 'protocol']])[0]

    if prediction == 1:
        respond_to_threat(data)
        return jsonify({"status":"malicious","action":"remediation triggered"})
    else:
        return jsonify({"status":"benign"})

if __name__ == '__main__':
    app.run(port=5000)

