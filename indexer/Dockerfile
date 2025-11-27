FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY indexer.py .
VOLUME ["/app/raw_html"]
CMD ["python", "indexer.py"]
