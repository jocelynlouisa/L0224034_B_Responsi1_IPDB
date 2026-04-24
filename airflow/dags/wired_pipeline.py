from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import requests
import psycopg2


API_URL = "http://host.docker.internal:8000/articles"


def load_to_postgres():

    response = requests.get(API_URL)
    articles = response.json()

    conn = psycopg2.connect(
        host="postgres",
        database="airflow",
        user="airflow",
        password="airflow",
        port=5432
    )

    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS wired_articles (
        id SERIAL PRIMARY KEY,
        title TEXT,
        url TEXT,
        description TEXT,
        author TEXT,
        scraped_at TIMESTAMP,
        source TEXT
    )
    """)

    for article in articles:

        cur.execute("""
        INSERT INTO wired_articles
        (title, url, description, author, scraped_at, source)
        VALUES (%s,%s,%s,%s,%s,%s)
        """,
        (
            article.get("title", ""),
            article.get("url", ""),
            article.get("description", ""),
            article.get("author", ""),
            article.get("scraped_at", None),
            article.get("source", "")
        ))

    conn.commit()
    cur.close()
    conn.close()


with DAG(
    dag_id="wired_scraping_pipeline",
    start_date=datetime(2026, 4, 24),
    schedule_interval="@daily",
    catchup=False
) as dag:

    task = PythonOperator(
        task_id="load_api_to_postgres",
        python_callable=load_to_postgres
    )

    task