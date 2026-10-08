import mlflow
from mlflow import MlflowClient

mlflow.set_tracking_uri('http://127.0.0.1:5000')

runs = mlflow.search_runs(experiment_names=['tp1-decouverte'],
                          order_by=['metrics.f1_test DESC'], max_results=1)
RUN_ID = runs.loc[0, 'run_id']
print('meilleur run :', RUN_ID, '| F1 =', round(runs.loc[0, 'metrics.f1_test'], 4))

mv = mlflow.register_model(f'runs:/{RUN_ID}/model', 'fraude-tp1')
MlflowClient().set_registered_model_alias('fraude-tp1', 'production', mv.version)
print('version', mv.version, 'promue en production')
