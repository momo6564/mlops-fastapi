from pathlib import Path

import joblib
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression

iris = load_iris()
model = LogisticRegression(max_iter=1000, random_state=42)
model.fit(iris.data[:, :2], iris.target)
joblib.dump((model, iris.target_names.tolist()), Path(__file__).with_name("model.joblib"))
