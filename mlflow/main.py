import mlflow
import mlflow.sklearn
from mlflow.models import infer_signature
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pandas as pd

# Set experiment
mlflow.set_experiment("Iris-Classification-Demo")

# Load dataset
data = load_iris()
X = pd.DataFrame(data.data, columns=data.feature_names)
y = data.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Start MLflow run
with mlflow.start_run():

    # Hyperparameter
    C = 1.0
    
    # Model
    model = LogisticRegression(C=C, max_iter=200)
    model.fit(X_train, y_train)

    # Predictions
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)

    # Log parameters
    mlflow.log_param("C", C)
    mlflow.log_param("max_iter", 200)

    # Log metric
    mlflow.log_metric("accuracy", acc)

    # Log model
    signature = infer_signature(X_train, model.predict(X_train))
    
    mlflow.sklearn.log_model(
        sk_model=model,
        artifact_path="model",
        signature=signature,
        input_example=X_train.head(),
        registered_model_name="IrisClassifier"
    )

    print("Accuracy:", acc)
