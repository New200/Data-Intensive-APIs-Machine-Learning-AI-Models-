from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
import jwt, time, os

SECRET = os.getenv("SECRET_KEY", "change_me")  # gets secret from env

app = FastAPI()

class PredictRequest(BaseModel):
    features: list

class PredictResponse(BaseModel):
    prediction: float

# --- JWT helper (simple)
def create_token(user_id: str):
    payload = {"sub": user_id, "iat": int(time.time())}
    return jwt.encode(payload, SECRET, algorithm="HS256")

def get_current_user(token: str = ""):
    try:
        payload = jwt.decode(token, SECRET, algorithms=["HS256"])
        return {"user_id": payload["sub"]}
    except Exception:
        raise HTTPException(401, "Invalid token")

# --- toy model loader
def load_model():
    return lambda x: sum(x)  # toy model: sum of features

model = load_model()

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/predict", response_model=PredictResponse)
async def predict(req: PredictRequest):
    pred = model(req.features)
    return {"prediction": pred}
