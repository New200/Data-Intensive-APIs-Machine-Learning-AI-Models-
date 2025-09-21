# api/app/prometheus.py
from prometheus_client import Counter, Histogram, generate_latest
from fastapi import Response

REQUEST_COUNT = Counter("api_requests_total", "Total API requests", ["path", "method", "status"])
REQUEST_LATENCY = Histogram("api_request_latency_seconds", "Request latency seconds", ["path"])

# Example usage in middleware
@app.middleware("http")
async def metrics_middleware(request, call_next):
    path = request.url.path
    method = request.method
    with REQUEST_LATENCY.labels(path).time():
        response = await call_next(request)
    REQUEST_COUNT.labels(path, method, response.status_code).inc()
    return response

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")
