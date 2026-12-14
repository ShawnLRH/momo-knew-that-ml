import json, math, os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

MODEL_PATH = os.environ.get("MODEL_PATH", "model.json")
app = FastAPI()
MODEL = None

def load_model(path=MODEL_PATH):
    global MODEL
    try:
        MODEL = json.load(open(path))     # numbers only: safe to load
    except (OSError, ValueError):
        MODEL = None                      # readiness will report it

load_model()

class Cell(BaseModel):                    # the schema checks inputs
    radius: float = Field(gt=5, lt=30)
    texture: float = Field(gt=5, lt=45)
    area: float = Field(gt=100, lt=2600)
    smoothness: float = Field(gt=0.04, lt=0.2)

def predict(row):
    m = MODEL
    z = [(x - mu) / sd for x, mu, sd in zip(row, m["mean"], m["scale"])]
    s = sum(a * b for a, b in zip(z, m["coef"])) + m["bias"]
    p = 1 / (1 + math.exp(-s))
    return {"label": "benign" if p >= .5 else "malignant",
            "probability_benign": round(p, 3)}

@app.get("/live")                         # liveness: the process is up
def live():
    return {"ok": True}

@app.get("/ready")                        # readiness: can it serve a prediction?
def ready():
    if MODEL is None:
        raise HTTPException(503, "model not loaded")
    return {"ok": True}

@app.post("/predict")
def predict_cell(c: Cell):
    if MODEL is None:
        raise HTTPException(503, "model not loaded")
    return predict([c.radius, c.texture, c.area, c.smoothness])
