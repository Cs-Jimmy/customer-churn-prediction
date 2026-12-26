from flask import Flask, request, jsonify, render_template
import pandas as pd
import joblib
import os
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder, OrdinalEncoder, FunctionTransformer
from sklearn.impute import SimpleImputer
from sklearn.ensemble import GradientBoostingClassifier

# App initialization
app = Flask(__name__)
MODEL_PATH = "churn_full_pipeline.pkl"
DATASET_PATH = "Dataset2_cleaned.csv"

# Service cleaner function
def service_cleaner(X):
    X = X.copy()
    cols_to_clean = [
        'MultipleLines', 'OnlineSecurity', 'OnlineBackup',
        'DeviceProtection', 'TechSupport',
        'StreamingTV', 'StreamingMovies'
    ]
    for col in cols_to_clean:
        X[col] = X[col].replace({
            'No internet service': 'No',
            'No phone service': 'No'
        })
    return X


# Model loader
def load_model():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError("Model file not found. Train it first!")
    return joblib.load(MODEL_PATH)

# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")

# TRAIN ENDPOINT
@app.route("/train", methods=["POST"])
def train_model():
    try:
        # Load cleaned dataset
        df = pd.read_csv(DATASET_PATH)

        X = df.drop(columns=["Churn"])
        y = df["Churn"]

        # Define column types (match your cleaned dataset)
        numerical = ['tenure', 'MonthlyCharges']  # Removed TotalCharges
        ordinal = ['Contract']
        nominal = [
            'gender', 'SeniorCitizen', 'Partner', 'Dependents',
            'PhoneService', 'MultipleLines', 'InternetService',
            'OnlineSecurity', 'OnlineBackup', 'DeviceProtection',
            'TechSupport', 'StreamingTV', 'StreamingMovies',
            'PaperlessBilling', 'PaymentMethod'
        ]

        # Create preprocessing pipelines
        num_pipe = Pipeline([
            ('imputer', SimpleImputer(strategy='median')),
            ('scaler', StandardScaler())
        ])

        ord_pipe = Pipeline([
            ('imputer', SimpleImputer(strategy='most_frequent')),
            ('encoder', OrdinalEncoder(
                categories=[['Month-to-month', 'One year', 'Two year']]
            ))
        ])

        nom_pipe = Pipeline([
            ('imputer', SimpleImputer(strategy='most_frequent')),
            ('onehot', OneHotEncoder(handle_unknown='ignore'))
        ])

        preprocessor = ColumnTransformer([
            ('num', num_pipe, numerical),
            ('ord', ord_pipe, ordinal),
            ('nom', nom_pipe, nominal)
        ])

        # Create model
        model_gb = GradientBoostingClassifier(
            n_estimators=300,
            learning_rate=0.05,
            max_depth=3,
            random_state=42
        )

        # Build full pipeline
        full_pipeline = Pipeline([
            ('cleaner', FunctionTransformer(service_cleaner)),
            ('preprocessor', preprocessor),
            ('model', model_gb)
        ])

        # Train model
        print("Training model...")
        full_pipeline.fit(X, y)
        print("Training complete!")

        # Save model
        joblib.dump(full_pipeline, MODEL_PATH)
        print(f"Model saved to {MODEL_PATH}")

        return jsonify({
            "status": "success",
            "message": "Model trained and saved successfully!"
        })

    except Exception as e:
        print(f"Training error: {str(e)}")
        return jsonify({"error": str(e)}), 500

# PREDICT ENDPOINT
@app.route("/predict", methods=["POST"])
def predict():
    try:
        payload = request.get_json()

        threshold = payload.get("threshold", 0.5)
        data = payload.get("data")

        # Convert to DataFrame
        if isinstance(data, dict):
            data = pd.DataFrame([data])
        else:
            data = pd.DataFrame(data)

        # Ensure numeric types for numerical columns
        data['tenure'] = pd.to_numeric(data['tenure'], errors='coerce')
        data['MonthlyCharges'] = pd.to_numeric(data['MonthlyCharges'], errors='coerce')

        # Load model
        model = load_model()

        # Make predictions
        proba_yes = model.predict_proba(data)[:, 1]
        pred = (proba_yes >= threshold).astype(int)

        result = pd.DataFrame({
            "Probability_Yes": proba_yes,
            "Prediction": pd.Series(pred).map({0: "No", 1: "Yes"})
        })

        return jsonify(result.to_dict(orient="records"))

    except Exception as e:
        print(f"Prediction error: {str(e)}")
        return jsonify({"error": str(e)}), 500


# RUN APP
if __name__ == "__main__":
    print("=" * 60)
    print("Starting Flask API...")
    print("📍 Open: http://127.0.0.1:5000")
    print("=" * 60)
    app.run(debug=True)