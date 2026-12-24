
from fastapi import FastAPI, Query, HTTPException
from database import get_metrics, get_latest_metric, get_metrics_summary

app = FastAPI()


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/metrics")
def get_all_metrics(limit: int = Query(default=100, ge=1, le=1000)):
    return get_metrics(limit)

@app.get("/metrics/latest")
def latest_metric():
    record = get_latest_metric()

    if record is None:
        raise HTTPException(
            status_code=404,
            detail="No monitoring records found"
        )

    return record

@app.get("/metrics/summary")
def metrics_summary():
    return get_metrics_summary()
