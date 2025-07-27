import sys
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.docker.operators.docker import DockerOperator
from datetime import datetime, timedelta
from docker.types import Mount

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
    dag_id = 'weather-api-dbt-orchestrator',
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

    task2 = DockerOperator(
        task_id = 'transform_data_task',
        image= 'ghcr.io/dbt-labs/dbt-postgres:1.9.latest',
        command= 'run', #debug   #init my_project
        working_dir= '/usr/app',
        mounts = [
            Mount( source = '/Users/prem/Documents/GD3_premnath.web84/2024 Data Engineering/Projects/1-weather-data-project/dbt/my_project',
                   target='/usr/app',
                   type='bind'),
            Mount( source = '/Users/prem/Documents/GD3_premnath.web84/2024 Data Engineering/Projects/1-weather-data-project/dbt/profiles.yml',
                   target='/root/.dbt/profiles.yml',
                   type='bind'),

        ],
        network_mode= '1-weather-data-project_my-network', #'my-network'
        docker_url= 'unix://var/run/docker.sock',
        auto_remove='success'

    )

    task1 >> task2
