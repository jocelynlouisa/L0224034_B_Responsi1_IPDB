from fastapi import FastAPI
import json
import os

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_PATH = os.path.join(BASE_DIR, "data", "articles.json")

@app.get("/articles")
def get_articles():

    if not os.path.exists(FILE_PATH):
        return {"error": "articles.json not found", "path": FILE_PATH}

    with open(FILE_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    return data