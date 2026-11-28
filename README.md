---
title: MLOps FastAPI Lab
sdk: docker
app_port: 7860
---

# MLOps FastAPI Lab

This API predicts Iris species from sepal length and width. The bundled model
was trained on the public scikit-learn Iris dataset.

## Run locally

```sh
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000/docs. Send `{"feature_1": 5.1, "feature_2": 3.5}`
to `POST /predict`. Expected response is HTTP 200 and `{"prediction":"setosa"}`.

## Deploy

Create a public Space named `mlops-fastapi-lab` using Docker → Blank. Upload
the extracted files to the root of the Space, including this README so the
Space gets the Docker SDK and port settings. Wait for the Space to show
**Running**.

Open the direct Space URL with `/docs` appended. Under `POST /predict`,
select **Try it out**, enter the sample input above, and select **Execute**.

For the Python check, run the following with the actual base URL of the Space.

```sh
python -m pip install requests
python verify.py https://YOUR-SPACE.hf.space
```

Submit the public Space page URL, the direct Swagger URL, and a screenshot
showing a successful **live** request with HTTP 200.

## Rebuild the model

Run `python train.py` with the dependencies installed.

## Render Docker deployment

The Docker build decodes the bundled model from model.joblib.b64.
For a local run from this repository, run python train.py to generate model.joblib.
