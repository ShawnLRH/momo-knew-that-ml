# Momo API (deployment project, Ch53)
    pip install -r requirements-dev.txt
    python train.py            # writes model.json (numbers only)
    pytest -q                  # 4 tests
    uvicorn app:app            # then:
    curl -X POST localhost:8000/predict -H "content-type: application/json" \
      -d '{"radius":12,"texture":20,"area":500,"smoothness":0.1}'
    curl localhost:8000/live ; curl localhost:8000/ready
Docker: `docker build -t momo-api . && docker run -p 8000:8000 momo-api` (Docker not tested here).
