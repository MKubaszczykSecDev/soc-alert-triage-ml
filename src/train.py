import pandas as pd
import joblib as jb
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from pathlib import Path
from datetime import datetime

INPUT_PATH = Path("/home/marcel/projects/soc-alert-triage-ml/data/processed/enriched_events.csv")
MODEL_PATH = Path("models/random_forest_triage.joblib")
MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
FEATURES_PATH = Path("models/feature_columns.joblib")

df = pd.read_csv(INPUT_PATH)
df["timestamp"] = pd.to_datetime(df["timestamp"])
df["hour"] = df["timestamp"].dt.hour
df["day_of_week"] = df["timestamp"].dt.day_of_week

y = df["is_impossible_travel"].astype(int)

dropped_columns = ["user", "ip", "timestamp", "country", "city", "speed_kmh", "is_impossible_travel"]
X = df.drop(columns=dropped_columns)

num_cols = ["lat", "lon", "distance_km", "time_diff_hours"]
X[num_cols] = X[num_cols].fillna(-1)

X["country_code"] = X["country_code"].fillna("UNKNOWN")

cat_cols = ["ip_status", "country_code"]
X = pd.get_dummies(X, columns=cat_cols)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

model_clf = RandomForestClassifier(n_estimators=100, class_weight="balanced", random_state=42)
model_clf.fit(X_train, y_train)
y_pred = model_clf.predict(X_test)

print(classification_report(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))

jb.dump(model_clf, MODEL_PATH)
jb.dump(list(X_train.columns), FEATURES_PATH)
