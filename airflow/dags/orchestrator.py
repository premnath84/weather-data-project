import sys
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

sys.path.append('/opt/airflow/api-request')


# def safe_main_callable():
#     from insert_records import main
#     return main()

def safe_main_callable():
    """Wrapper function to safely import and execute main"""
    try:
        from insert_records import main
        return main()
    except Exception as e:
        print(f"Error executing main: {e}")
        raise

default_args = {
    'description' : 'A DAG to orchestrate data',
    'start_date': datetime(2025, 4, 30),
    'catchup': False
}

dag = DAG (
    dag_id = 'weather-api-orchestrator',
    default_args = default_args,
    schedule = timedelta(minutes=5)
)

# with dag:
#     task1 = PythonOperator(
#         task_id= 'ingest_data_task',
#         python_callable=safe_main_callable
#     )
    #task2

with dag:
    task1 = PythonOperator(
        task_id= 'ingest_data_task',
        python_callable=safe_main_callable
    )