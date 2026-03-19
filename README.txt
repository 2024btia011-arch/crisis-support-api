Crisis Support API - FastAPI Project
=====================================

Setup:
  pip install -r requirements.txt

Run:
  uvicorn main:app --host 0.0.0.0 --port 5000 --reload

Endpoints:
  GET  /refugee-route       - Safe route analysis
  POST /truth-shield        - Misinformation detection
  POST /panic-meter         - Panic level assessment
  POST /interrogate-dss     - Decision support system query

Interactive docs:
  http://localhost:5000/docs
