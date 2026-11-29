# MLOps FastAPI Lab

This Dockerized FastAPI service predicts Iris species from sepal length and width using a Logistic Regression model trained on scikit-learn's public Iris dataset.

## API

- Swagger UI: `/docs`
- Prediction endpoint: `POST /predict`
- Example request: `{"feature_1": 5.1, "feature_2": 3.5}`
- Example response: `{"prediction":"setosa"}`

## Run locally

Install dependencies and train the bundled model:

```sh
python -m pip install -r requirements.txt
python train.py
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000/docs` to test a prediction.

## Deploy

The repository includes a Dockerfile and a base64-encoded model artifact. The container decodes the model at build time and listens on the `PORT` environment variable, defaulting to 7860.

The project is deployed to Back4app Web Deployment. Free deployment URLs expire after a limited period and can be restored by deploying the app again.
