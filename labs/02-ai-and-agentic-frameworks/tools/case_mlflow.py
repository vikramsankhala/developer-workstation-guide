import mlflow
mlflow.set_tracking_uri("sqlite:///mlf.db")
mlflow.set_experiment("helpdesk")
with mlflow.start_run():
    mlflow.log_param("floor",0.2); mlflow.log_metric("accuracy",0.9)
print(mlflow.search_runs()[["params.floor","metrics.accuracy"]])
