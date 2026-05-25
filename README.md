# 🏦 Banking AI Agent

> **Course:** Applications of Natural Language Processing in Industry
> **Project:** REST, gRPC and Deployment with Docker
> **Lecturer:** Dr. Nguyen Hong Buu Long

---

## 🎬 Video Demonstration

| | |
|---|---|
| 📹 **Video Demo Link** | [Click here to watch] https://drive.google.com/drive/folders/1kTwx32xGreWxKRW-DLORve58HNawy_r2?usp=sharing |

> *(Replace the link above with your actual Google Drive video link)*

---

## 📐 System Architecture

```
                   ┌──────────────────────────────────┐
                   │        Docker Container          │
                   │   Intent-Service (Port: 50051)   │
                   │   - gRPC Server                  │
                   │   - Calls Ollama for intent      │
                   └─────────────┬────────────────────┘
                                 │ gRPC
                                 │ (intent, confidence, reason)
                   ┌─────────────▼────────────────────┐
┌───────────────┐  │        Docker Container          │
│Docker Container│  │   Backend / API Gateway          │
│  Frontend     │◄─│         Port: 8000               │
│  Streamlit    │  │                                  │
│  Port: 8501   │  │  Nodes:                          │
└───────────────┘  │  1. Intent Node   (gRPC call)    │
      ▲            │  2. Priority Node (HIGH/NORMAL)  │
      │ REST API   │  3. Policy Node   (retrieve)     │
      │            │  4. Draft Node    (Ollama call)  │
  Customer         │  5. Validation Node              │
  Message          │  6. Router Node                  │
                   └─────────────┬────────────────────┘
                                 │ HTTP
                   ┌─────────────▼────────────────────┐
                   │        Ollama Server             │
                   │   (Google Colab - GPU T4)        │
                   │   Model: gpt-oss:20b             │
                   │   Port: 11434                    │
                   │   Tunnel: pinggy.io              │
                   └──────────────────────────────────┘
```

### Container Roles

| Container | Port | Role |
|---|---|---|
| `banking-frontend` | 8501 | Streamlit UI — user interaction interface |
| `banking-backend` | 8000 | FastAPI API Gateway — orchestrates the full agentic workflow |
| `intent-service` | 50051 | gRPC microservice — classifies customer message intent |

### Docker Networks

| Network | Connected Services |
|---|---|
| `banking_public_net` | `frontend` ↔ `backend` |
| `banking_internal_net` | `backend` ↔ `intent-service` |

---

## 📁 Project Structure

```
banking-service/
├── backend/
│   ├── app/
│   │   ├── agent/
│   │   │   └── orchestrator.py          # Runs the full agentic workflow
│   │   ├── clients/
│   │   │   ├── base.py                  # Base HTTP client with Pinggy header
│   │   │   ├── grpc_intent_client.py    # gRPC client → intent-service
│   │   │   ├── ollama_client.py         # HTTP client → Ollama
│   │   │   └── intent_grpc/
│   │   │       ├── __init__.py
│   │   │       ├── intent_service_pb2.py      # Auto-generated
│   │   │       └── intent_service_pb2_grpc.py # Auto-generated
│   │   ├── core/
│   │   │   ├── schemas.py               # Pydantic request/response models
│   │   │   └── settings.py              # Environment-based configuration
│   │   ├── data/
│   │   │   └── policies.py              # Banking policy content per intent
│   │   ├── nodes/
│   │   │   ├── intent_node.py           # Calls Intent Service via gRPC
│   │   │   ├── priority_node.py         # Assigns HIGH/NORMAL priority
│   │   │   ├── policy_node.py           # Retrieves policy by intent
│   │   │   ├── draft_node.py            # Generates reply via Ollama
│   │   │   ├── validation_node.py       # Validates final output
│   │   │   └── router_node.py           # Routes to urgent/standard queue
│   │   └── main.py                      # FastAPI app definition
│   ├── Dockerfile
│   ├── requirements.txt
│   └── run.py
│
├── frontend/
│   ├── interface.py                     # Streamlit UI
│   ├── Dockerfile
│   └── requirements.txt
│
├── intent_service/
│   ├── app/
│   │   ├── clients/
│   │   │   ├── base.py
│   │   │   └── ollama_client.py
│   │   ├── core/
│   │   │   ├── schemas.py
│   │   │   └── settings.py
│   │   ├── data/
│   │   │   └── policies.py
│   │   └── nodes/
│   │       └── intent_node.py           # Intent classification via Ollama
│   ├── intent_service.proto             # gRPC service definition
│   ├── intent_service_pb2.py            # Auto-generated from .proto
│   ├── intent_service_pb2_grpc.py       # Auto-generated from .proto
│   ├── server.py                        # gRPC server entry point
│   ├── client.py                        # Test gRPC client
│   ├── Makefile
│   ├── Dockerfile
│   └── requirements.txt
│
└── docker-compose.yml
```

---

## ⚙️ API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/health` | Check if the system is running |
| `GET` | `/config` | Return current system configuration |
| `POST` | `/run-agent` | Execute the full agentic workflow |

### POST /run-agent — Example

**Request:**
```json
{
  "message": "I want to check my account balance"
}
```

**Response:**
```json
{
  "intent": "account_balance_inquiry",
  "confidence": 0.97,
  "priority": "NORMAL",
  "policy": "Customers can check balance via app, ATM, or by calling hotline 1800-xxxx.",
  "draft_reply": "You can check your account balance through our mobile app, nearest ATM, or by calling our 24/7 hotline at 1800-xxxx.",
  "missing_info": "",
  "next_action": "none"
}
```

---

## 🚀 Setup & Installation

### Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop) installed and running
- Python 3.10+
- Google Colab account (for Ollama GPU)

---

### Step 1 — Start Ollama on Google Colab

Open `Ollama.ipynb` on Google Colab (select GPU T4 runtime) and run all cells:

**Cell 1 — Install and start Ollama:**
```python
!curl -fsSL https://ollama.com/install.sh | sh

import os, subprocess, threading, time
env = os.environ.copy()
env["OLLAMA_HOST"] = "0.0.0.0"
env["OLLAMA_ORIGINS"] = "*"

def run_ollama_serve():
    subprocess.Popen(["ollama", "serve"], env=env)

thread = threading.Thread(target=run_ollama_serve)
thread.start()
time.sleep(5)
```

**Cell 2 — Pull model:**
```python
!ollama pull gpt-oss:20b
```

**Cell 3 — Create public tunnel:**
```python
import subprocess, threading, time

def run_tunnel():
    process = subprocess.Popen(
        ["ssh", "-p", "443", "-R0:localhost:11434",
         "-o", "StrictHostKeyChecking=no", "qr@a.pinggy.io"],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT
    )
    for line in process.stdout:
        print(line.decode(), end="")

thread = threading.Thread(target=run_tunnel)
thread.daemon = True
thread.start()
time.sleep(5)
```

Copy the tunnel URL from output, e.g.:
```
https://xxxx-xx-xx-xx-xx.run.pinggy-free.link
```

> ⚠️ **Keep the Colab tab open!** The free tunnel expires after 60 minutes.

---

### Step 2 — Generate gRPC Code from .proto File

```bash
cd banking-service/intent_service

# Install grpcio-tools
pip install grpcio-tools==1.80.0

# Generate Python gRPC stubs from .proto
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. intent_service.proto
```

Or use the Makefile:
```bash
make
```

This generates two files:
- `intent_service_pb2.py`
- `intent_service_pb2_grpc.py`

---

### Step 3 — Copy gRPC Stubs to Backend

```bash
# Windows (PowerShell)
New-Item -ItemType Directory -Path "..\backend\app\clients\intent_grpc" -Force
Copy-Item "intent_service_pb2.py" "..\backend\app\clients\intent_grpc\"
Copy-Item "intent_service_pb2_grpc.py" "..\backend\app\clients\intent_grpc\"
New-Item -ItemType File -Path "..\backend\app\clients\intent_grpc\__init__.py" -Force

# Linux / Mac
mkdir -p ../backend/app/clients/intent_grpc
cp intent_service_pb2.py ../backend/app/clients/intent_grpc/
cp intent_service_pb2_grpc.py ../backend/app/clients/intent_grpc/
touch ../backend/app/clients/intent_grpc/__init__.py
```

---

### Step 4 — Configure Ollama URL

Edit `docker-compose.yml` and replace the Ollama URL with your Colab tunnel URL:

```yaml
environment:
  OLLAMA_BASE_URL: https://YOUR-TUNNEL-URL.run.pinggy-free.link
```

---

### Step 5 — Build Docker Images

```bash
cd banking-service
docker-compose build
```

---

### Step 6 — Run with Docker Compose

```bash
docker-compose up
```

> First build takes approximately **5–10 minutes**.

To run in background (detached mode):
```bash
docker-compose up -d
```

---

### Step 7 — Access the System

| Service | URL | Description |
|---|---|---|
| 🖥️ Frontend | http://localhost:8501 | Streamlit chat interface |
| 📖 API Docs | http://localhost:8000/docs | Swagger UI |
| ❤️ Health Check | http://localhost:8000/health | System status |
| ⚙️ Config | http://localhost:8000/config | Current configuration |

---

## 🛑 Stopping the System

```bash
docker-compose down
```

---

## 🔄 Renewing Ollama Tunnel

The free Pinggy tunnel expires every **60 minutes**. To renew:

1. Go back to Colab → re-run the tunnel cell
2. Copy the new URL
3. Update `docker-compose.yml`:
   ```yaml
   OLLAMA_BASE_URL: https://NEW-URL.run.pinggy-free.link
   ```
4. Restart the system:
   ```bash
   docker-compose down
   docker-compose up --build
   ```

---

## 🧩 Agentic Workflow

```
  Customer Message
        │
        ▼
  ┌─────────────┐
  │ Intent Node │──► gRPC ──► Intent Service ──► Ollama (classify)
  └──────┬──────┘
         │ intent, confidence, reason
         ▼
  ┌───────────────┐
  │ Priority Node │──► assigns HIGH or NORMAL
  └──────┬────────┘
         │
         ▼
  ┌─────────────┐
  │ Policy Node │──► retrieves relevant banking policy
  └──────┬──────┘
         │
         ▼
  ┌────────────┐
  │ Draft Node │──► HTTP ──► Ollama (generate reply)
  └──────┬─────┘
         │ draft_reply, missing_info, next_action
         ▼
  ┌──────────────────┐
  │ Validation Node  │──► validates output completeness
  └──────┬───────────┘
         │
         ▼
  ┌─────────────┐
  │ Router Node │──► routes to urgent_queue or standard_queue
  └──────┬──────┘
         │
         ▼
   Final Response
```

---

## 📋 Supported Intents

| Intent | Trigger Example | Priority |
|---|---|---|
| `account_balance_inquiry` | "Check my balance" | NORMAL |
| `fund_transfer` | "Transfer money to..." | HIGH |
| `loan_inquiry` | "I want to apply for a loan" | NORMAL |
| `card_services` | "My card was stolen" | HIGH |
| `transaction_dispute` | "I didn't make this transaction" | HIGH |
| `general_inquiry` | "What are your working hours?" | NORMAL |

---

## 🔧 Environment Variables

| Variable | Service | Description |
|---|---|---|
| `OLLAMA_BASE_URL` | backend, intent-service | URL of Ollama server |
| `OLLAMA_MODEL` | backend | Model name for response generation |
| `INTENT_MODEL_NAME` | intent-service | Model name for intent classification |
| `INTENT_SERVICE_HOST` | backend | Hostname of intent-service container |
| `INTENT_SERVICE_PORT` | backend | gRPC port of intent-service |
| `GRPC_PORT` | intent-service | Port for gRPC server |
| `API_BASE_URL` | frontend | URL of backend API |
