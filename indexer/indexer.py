import os
import json
import redis
import time
from bs4 import BeautifulSoup
from opensearchpy import OpenSearch

REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
OPENSEARCH_HOST = os.getenv("OPENSEARCH_HOST", "opensearch")
OPENSEARCH_PORT = int(os.getenv("OPENSEARCH_PORT", 9200))
RAW_HTML_DIR = "/app/raw_html"

r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)
client = OpenSearch([{'host': OPENSEARCH_HOST, 'port': OPENSEARCH_PORT}])

INDEX = "lumen"

if not client.indices.exists(INDEX):
    # simple mapping: text fields and keyword for url
    mapping = {
        "mappings": {
            "properties": {
                "url": {"type": "keyword"},
                "title": {"type": "text"},
                "text": {"type": "text"},
                "timestamp": {"type": "date"}
            }
        }
    }
    client.indices.create(index=INDEX, body=mapping)
    print("Created index:", INDEX)

print("Indexer started. Waiting for messages in index_queue...")

while True:
    msg = r.brpop('index_queue', 0)
    if not msg:
        time.sleep(1)
        continue
    _, payload = msg
    data = json.loads(payload)
    url = data.get("url")
    filename = data.get("filename")
    html_path = os.path.join(RAW_HTML_DIR, filename)
    try:
        with open(html_path, 'r', encoding='utf-8') as f:
            html = f.read()
    except Exception as e:
        print("Could not open file", html_path, e)
        continue

    soup = BeautifulSoup(html, "html.parser")
    title = soup.title.string.strip() if soup.title and soup.title.string else ""
    text = soup.get_text(separator="\n", strip=True)
    doc = {
        "url": url,
        "title": title,
        "text": text,
        "timestamp": int(time.time() * 1000)
    }
    client.index(index=INDEX, body=doc)
    print("Indexed:", url)
