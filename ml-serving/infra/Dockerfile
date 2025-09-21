FROM python:3.11-slim
WORKDIR /app

# copy requirements first
COPY ./api/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# then copy the app
COPY ./api/app /app

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
