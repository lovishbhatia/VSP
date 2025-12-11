import mlflow
import mlflow.tensorflow

def log_experiment(model, params, metrics):
    mlflow.log_params(params)
    mlflow.log_metrics(metrics)
    mlflow.tensorflow.log_model(model, "model")

print("MLflow tracker placeholder")