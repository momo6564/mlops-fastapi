from pathlib import Path

import joblib
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, Field

model, species_names = joblib.load(Path(__file__).with_name("model.joblib"))
app = FastAPI(title="Iris Prediction API", version="1.0.0")


class PredictionInput(BaseModel):
    feature_1: float = Field(gt=0, allow_inf_nan=False, description="Sepal length in cm", examples=[5.1])
    feature_2: float = Field(gt=0, allow_inf_nan=False, description="Sepal width in cm", examples=[3.5])


class PredictionOutput(BaseModel):
    prediction: str


@app.get("/", include_in_schema=False)
def docs_redirect():
    return RedirectResponse("/docs")


@app.post("/predict", response_model=PredictionOutput)
def predict(features: PredictionInput):
    class_index = int(model.predict([[features.feature_1, features.feature_2]])[0])
    return PredictionOutput(prediction=species_names[class_index])
