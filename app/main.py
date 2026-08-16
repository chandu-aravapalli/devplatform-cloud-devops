from fastapi import FastAPI, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = FastAPI(title="DevPlatform Demo Service")
requests = Counter("http_requests_total", "HTTP requests", ["path"])

@app.get("/health")
def health():
    requests.labels("/health").inc()
    return {"status":"healthy"}

@app.get("/api/version")
def version():
    requests.labels("/api/version").inc()
    return {"service":"devplatform-demo","version":"1.0.0"}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
