# ✉️ AIVONEX — AI Email Reply Assistant 
<img width="1600" height="709" alt="WhatsApp Image 2026-05-12 at 4 22 58 PM" src="https://github.com/user-attachments/assets/3afb8b50-9eb3-4989-b697-e0427bdb334e" />
<img width="1600" height="678" alt="WhatsApp Image 2026-05-12 at 4 23 52 PM" src="https://github.com/user-attachments/assets/2e05a145-e1a5-41df-af22-c1665a57bbc9" />


**Group 1: Business Automation | Project 1**

> Generates professional, AI-powered email replies for client, HR, sales, complaint, follow-up, intro, meeting, and apology emails — powered by Anthropic Claude Sonnet.

---

## 🗂 Project Structure

```
email_assistant_v2/
├── main.py                         ← FastAPI app entry point
├── config.py                       ← Pydantic settings (.env support)
├── requirements.txt
├── .env.example
└── app/
    ├── routers/
    │   └── email_router.py         ← All API endpoints
    ├── services/
    │   └── ai_service.py           ← Claude async integration + prompt engine
    ├── models/
    │   └── schemas.py              ← Pydantic v2 request/response schemas
    └── utils/
        └── logger.py               ← Structured logger
```

---

## 🚀 Quick Start

### 1. Setup environment
```bash
git clone <repo> && cd email_assistant_v2
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Add your ANTHROPIC_API_KEY to .env
```

### 2. Run the server
```bash
python main.py
# OR
uvicorn main:app --reload --port 8000
```

### 3. Open docs
```
http://localhost:8000/docs     ← Swagger UI
http://localhost:8000/redoc    ← ReDoc
```

---

## 📡 API Endpoints

| Method   | Endpoint                      | Description                    |
|----------|-------------------------------|--------------------------------|
| `POST`   | `/api/v1/email/generate`      | Generate one email reply       |
| `POST`   | `/api/v1/email/generate/batch`| Generate up to 10 replies      |
| `GET`    | `/api/v1/email/history`       | Get recent generation history  |
| `DELETE` | `/api/v1/email/history`       | Clear history                  |
| `GET`    | `/api/v1/email/options`       | List types, tones, lengths     |
| `GET`    | `/health`                     | Health check                   |

---

## 📬 Example Request

```bash
curl -X POST http://localhost:8000/api/v1/email/generate \
  -H "Content-Type: application/json" \
  -d '{
    "email_type": "client",
    "tone": "Professional",
    "length": "standard",
    "original_email": "Hi, following up on last week invoice. When can we expect payment?",
    "context": "Net-30 terms. Invoice #INV-2025-047. Client: TechCorp."
  }'
```

### Response
```json
{
  "success": true,
  "reply": "Dear [Name],\n\nThank you for following up...",
  "email_type": "client",
  "tone": "Professional",
  "length": "standard",
  "word_count": 87,
  "char_count": 512,
  "model_used": "claude-sonnet-4-20250514"
}
```

---

## ⚙️ Supported Options

| Category     | Options |
|--------------|---------|
| Email Types  | client, hr, sales, complaint, followup, intro, meeting, apology |
| Tones        | Professional, Formal, Friendly, Concise, Empathetic, Assertive |
| Lengths      | brief (2–3 sentences), standard (1–2 paragraphs), detailed (3+) |

---

## 🛠 Tech Stack

| Layer    | Technology               |
|----------|--------------------------|
| Backend  | FastAPI 0.115 (async)    |
| AI Model | Anthropic Claude Sonnet  |
| Schemas  | Pydantic v2              |
| Server   | Uvicorn (ASGI)           |
| Python   | 3.11+                    |

---

*Developed by AIVONEX — AI/ML Solutions | Bahawalpur, Pakistan 🇵🇰*
