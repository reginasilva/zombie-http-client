# 🧟 Zombie HTTP Client — Avoid stale connections and zombie mode in Python FastAPI apps

After production failures caused by stale TCP connections, we rebuilt our FastAPI HTTP client to avoid **zombie mode** — where the app looks healthy, but fails real API calls.

---

## 🧠 What is a "zombie" application?

A **zombie application** is one that **appears alive** — health checks like `/health` return `200 OK` — but it's **dead inside**:

- Critical endpoints start returning timeouts
- It cannot reach external services (e.g. via HTTP)
- The app fails silently or with `ConnectTimeout`
- Only a restart brings it back

This happens, for example, when the app tries to reuse **stale TCP connections** after long idle periods. Load balancers (e.g. AWS ELB) or NAT gateways have closed the connection, but the app doesn't know.

---

## ✅ What this project includes

- [x] HTTP client with one connection per request (no pool)
- [x] Retry strategy on transient errors
- [x] Timeout configuration via environment variables
- [x] Clean logging and error handling
- [x] Route integration with FastAPI
- [x] Test with `pytest`
- [x] Stress test example with `k6`

---

## 🚀 Running locally

### 🧰 Requirements

- Python 3.11+
- pip

### 1. Install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Start server
```bash
uvicorn app.main:app --reload
```
Access: http://localhost:8000/home 

## 🧪 Run tests
```bash
pytest
```
## 🔁 Run stress test (requires k6):
```bash
k6 run scripts/k6_test.js
```

## 📖 Related Medium article (coming soon)
This repo was created for our article series:

- How we killed zombie mode in our FastAPI app
- Why stale connections caused chaos
- One session per request: performance vs reliability

## License
MIT — clone it, fork it, break zombie mode.