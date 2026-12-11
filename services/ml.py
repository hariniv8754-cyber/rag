from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, r2_score


MODEL_PATH = Path("models/model.joblib")


def train_model():

    np.random.seed(42)

    size = 1000

    hours = np.random.uniform(0, 10, size)
    attendance = np.random.uniform(40, 100, size)
    assignments = np.random.randint(0, 21, size)

    marks = (
        15
        + hours * 4
        + attendance * 0.35
        + assignments * 1.2
        + np.random.normal(0, 5, size)
    )

    marks = np.clip(marks, 0, 100)

    X = pd.DataFrame({
        "hours_studied": hours,
        "attendance_percentage": attendance,
        "assignments_completed": assignments
    })

    y = marks

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = Pipeline([
        ("scaler", StandardScaler()),
        ("regressor", RandomForestRegressor(
            n_estimators=100,
            random_state=42
        ))
    ])

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print("MAE:", mean_absolute_error(y_test, predictions))
    print("R2 Score:", r2_score(y_test, predictions))

    MODEL_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    joblib.dump(model, MODEL_PATH)

    return model


def load_model():

    if not MODEL_PATH.exists():
        return train_model()

    return joblib.load(MODEL_PATH)


def predict_marks(model, data):

    input_data = pd.DataFrame([{
        "hours_studied": data.hours_studied,
        "attendance_percentage": data.attendance_percentage,
        "assignments_completed": data.assignments_completed
    }])

    prediction = model.predict(input_data)[0]

    return round(float(np.clip(prediction, 0, 100)), 2)