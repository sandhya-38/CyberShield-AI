import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# ==========================================
# Dataset Path
# ==========================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET = os.path.join(
    BASE_DIR,
    "dataset",
    "network_traffic.csv"
)

# ==========================================
# Load Dataset
# ==========================================

print("Loading Dataset...")

df = pd.read_csv(DATASET)

print(df.head())

# ==========================================
# Remove Missing Values
# ==========================================

df.dropna(inplace=True)

# ==========================================
# Encode Label
# ==========================================

label_encoder = LabelEncoder()

df["label"] = label_encoder.fit_transform(df["label"])

# ==========================================
# Features and Target
# ==========================================

X = df.drop("label", axis=1)

y = df["label"]

# ==========================================
# Scale Features
# ==========================================

scaler = StandardScaler()

X = scaler.fit_transform(X)

# ==========================================
# Train Test Split
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.20,

    random_state=42

)

# ==========================================
# Train Model
# ==========================================

print("Training Random Forest...")

model = RandomForestClassifier(

    n_estimators=200,

    random_state=42

)

model.fit(

    X_train,

    y_train

)

# ==========================================
# Evaluate
# ==========================================

prediction = model.predict(X_test)

accuracy = accuracy_score(

    y_test,

    prediction

)

print()

print("="*50)

print("Accuracy :", accuracy)

print("="*50)

print()

print(

    classification_report(

        y_test,

        prediction

    )

)

# ==========================================
# Save Model
# ==========================================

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

joblib.dump(

    model,

    MODEL_PATH

)

joblib.dump(

    scaler,

    SCALER_PATH

)

joblib.dump(

    label_encoder,

    ENCODER_PATH

)

print()

print("Model Saved Successfully")

print("Location :", MODEL_PATH)

print()

print("Scaler Saved Successfully")

print("Encoder Saved Successfully")