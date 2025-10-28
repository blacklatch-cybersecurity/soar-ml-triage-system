import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

data = pd.read_csv('data/alerts.csv')

le = LabelEncoder()
data['protocol'] = le.fit_transform(data['protocol'])
data['severity'] = data['severity'].map({'low':0, 'medium':1, 'high':2})
X = data[['severity', 'protocol']]
y = data['label'].map({'benign':0, 'malicious':1})

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

print(f"Model Accuracy: {model.score(X_test, y_test)*100:.2f}%")
joblib.dump(model, 'soar_model.pkl')
print("✅ Model saved as soar_model.pkl")
