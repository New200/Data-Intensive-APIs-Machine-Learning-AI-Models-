# api/app/tasks.py
from celery import Celery
import boto3
import os

CELERY_BROKER = os.getenv("CELERY_BROKER", "pyamqp://guest@rabbitmq//")
celery = Celery("tasks", broker=CELERY_BROKER, backend="redis://redis:6379/0")

@celery.task(bind=True)
def predict_task(self, features):
    # load model either from cached object or S3
    # do preprocessing, batch logic, etc.
    model = lambda x: sum(x)
    return model(features)


#endpoint to enqueue

from fastapi import BackgroundTasks

@app.post("/predict/async")
async def predict_async(req: PredictRequest, user=Depends(get_current_user)):
    task = predict_task.delay(req.features)
    return {"task_id": task.id}
