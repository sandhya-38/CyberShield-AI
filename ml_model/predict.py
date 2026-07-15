import os
import joblib
import numpy as np

# ==========================================
# Base Directory
# ==========================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "ml_model",
    "random_forest.pkl"
)

SCALER_PATH = os.path.join(
    BASE_DIR,
    "ml_model",
    "scaler.pkl"
)

ENCODER_PATH = os.path.join(
    BASE_DIR,
    "ml_model",
    "label_encoder.pkl"
)

# ==========================================
# Load Model
# ==========================================

model = joblib.load(MODEL_PATH)

scaler = joblib.load(SCALER_PATH)

encoder = joblib.load(ENCODER_PATH)

# ==========================================
# Prediction Function
# ==========================================

def predict_attack(duration, packets, bytes_sent, protocol):

    features = np.array([[
        duration,
        packets,
        bytes_sent,
        protocol
    ]])

    features = scaler.transform(features)

    prediction = model.predict(features)

    label = encoder.inverse_transform(prediction)

    return label[0]


# ==========================================
# Test
# ==========================================

if __name__ == "__main__":

    result = predict_attack(

        duration=15,

        packets=200,

        bytes_sent=5000,

        protocol=6

    )

    print("Prediction :", result)