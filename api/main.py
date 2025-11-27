from fastapi import FastAPI, Query
from opensearchpy import OpenSearch
import os

app = FastAPI()
OPENSEARCH_HOST = os.getenv("OPENSEARCH_HOST", "opensearch")
OPENSEARCH_PORT = int(os.getenv("OPENSEARCH_PORT", 9200))
client = OpenSearch([{"host": OPENSEARCH_HOST, "port": OPENSEARCH_PORT}])
INDEX = "lumen"

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/search")
def search(q: str = Query(..., min_length=1)):
    body = {
        "query": {
            "multi_match": {
                "query": q,
                "fields": ["title^3", "text"]
            }
        },
        "size": 20
    }
    res = client.search(index=INDEX, body=body)
    hits = []
    for h in res["hits"]["hits"]:
        src = h["_source"]
        hits.append({
            "url": src.get("url"),
            "title": src.get("title",""),
            "snippet": (src.get("text","")[:400] + "...") if src.get("text") else ""
        })
    return {"results": hits}
