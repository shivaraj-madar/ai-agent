# Basic AI Agent System

A simple rule-based AI agent built with Python and Flask, containerized with Docker, and automated using n8n workflows.

---

## What This Does

The agent receives a message, checks what the user is asking, and returns a response. It runs as a web server inside Docker so n8n can talk to it automatically.

---

## Project Files

```
ai-agent/
├── agent.py        # main AI agent with Flask web server
├── Dockerfile      # builds the Docker container
└── README.md       # this file
```

---

## How It Works

```
User → n8n Webhook → HTTP Request → AI Agent (Flask) → Response back to User
```

1. User sends a POST request to the n8n webhook
2. n8n forwards the message to the AI agent running on port 5000
3. The agent checks the message and returns a response
4. n8n sends the response back to the user

---

## Requirements

- Python 3.10+
- Docker Desktop
- n8n (via Docker)

---

## Setup and Run

### 1. Clone the repo

```bash
git clone https://github.com/yourusername/ai-agent.git
cd ai-agent
```

### 2. Build the Docker image

```bash
docker build -t ai-agent .
```

### 3. Run the agent container

```bash
docker run -p 5000:5000 ai-agent
```

You should see:
```
* Running on http://0.0.0.0:5000
```

### 4. Start n8n

```bash
docker run -it --rm -p 5678:5678 n8nio/n8n
```

Open browser at `http://localhost:5678`

---

## Test the Agent Directly

**PowerShell (Windows):**
```powershell
Invoke-WebRequest -Uri "http://localhost:5000/chat" -Method POST -ContentType "application/json" -Body '{"message": "hello"}' -UseBasicParsing
```

**Mac / Linux:**
```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "hello"}'
```

---

## Sample Responses

| Message | Response |
|---|---|
| hello | Hello! How can I assist you? |
| price | Please check the product catalog for prices. |
| help | Sure! I am here to help you. |
| anything else | I will forward your request to the support team. |

---

## n8n Workflow Setup

1. Open `http://localhost:5678` and create an account
2. Create a new workflow
3. Add these 3 nodes in order:

| Node | Setting | Value |
|---|---|---|
| Webhook | HTTP Method | POST |
| Webhook | Respond | Using Respond to Webhook Node |
| HTTP Request | Method | POST |
| HTTP Request | URL | http://host.docker.internal:5000/chat |
| HTTP Request | Body | `{"message": "{{ $json.body.message }}"}` |
| Respond to Webhook | Respond With | Text |
| Respond to Webhook | Response Body | `{{ $json.response }}` |

4. Click **Save** and activate the workflow

---

## Dockerfile

```dockerfile
FROM python:3.10
WORKDIR /app
COPY agent.py .
RUN pip install flask
CMD ["python", "agent.py"]
```

---

## Concepts Used

- **Tool-using agent** - agent uses Flask as a tool to handle HTTP requests
- **Memory system** - stores conversation history in a list
- **RAG** - searches a small knowledge base before responding
- **Task planning** - decides which response to give based on the input
- **Multi-agent** - n8n and the Python agent work together as two separate agents

---

## Built With

- Python 3.10
- Flask
- Docker
- n8n

---

*Assignment - Building a Basic AI Agent | March 2026*
