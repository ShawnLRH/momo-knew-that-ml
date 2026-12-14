import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from fastapi.testclient import TestClient
import app as appmod

OK = {"radius": 12, "texture": 20, "area": 500, "smoothness": 0.1}

def test_live_and_ready():
    c = TestClient(appmod.app)
    assert c.get("/live").json() == {"ok": True}
    assert c.get("/ready").status_code == 200

def test_predict_valid_and_repeatable():
    c = TestClient(appmod.app)
    a, b = c.post("/predict", json=OK), c.post("/predict", json=OK)
    assert a.status_code == 200 and a.json() == b.json()
    assert a.json()["label"] in ("benign", "malignant")

def test_bad_input_rejected():
    c = TestClient(appmod.app)
    assert c.post("/predict", json=dict(OK, radius=99)).status_code == 422
    assert c.post("/predict", json={"radius": 12}).status_code == 422
    assert c.post("/predict", json=dict(OK, radius="big")).status_code == 422

def test_not_ready_without_model():
    appmod.load_model("does_not_exist.json")
    c = TestClient(appmod.app)
    assert c.get("/live").status_code == 200          # alive...
    assert c.get("/ready").status_code == 503         # ...but not ready
    assert c.post("/predict", json=OK).status_code == 503
    appmod.load_model()
