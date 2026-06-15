# HPCL Lead Pipeline API

Agentic AI pipeline that turns unstructured industrial news and tender notices into scored, actionable sales leads for HPCL Direct Sales.

> **Live docs:** Run the API locally and open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) for interactive Swagger UI.

---

## Problem Statement

HPCL sales teams monitor large volumes of unstructured signals—news articles, tender floats, expansion announcements—to spot fuel, bitumen, and lubricant opportunities. Manual review is slow, inconsistent, and easy to miss across regions.

Sales analysts need a system that filters noise, extracts structured lead data, maps products, and prioritizes follow-up—without reading every article end to end.

---

## Solution Overview

This project is a **modular agentic AI backend** built with **FastAPI** and **OpenAI**. Users submit raw text via a single API call; a four-stage pipeline classifies the signal, extracts company context, infers HPCL product demand, and returns a scored lead with urgency and regional routing.

Non-industrial content is rejected early to save LLM cost and keep responses focused.

---

## Business Impact

- **Faster lead discovery** — converts free-text signals into structured leads in seconds
- **Less manual screening** — filters non-industrial noise before deeper analysis
- **Better prioritization** — score, urgency, and next-action guidance for sales teams
- **Regional routing** — assigns leads to the nearest Direct Sales region
- **Extensible feedback loop** — endpoint ready for won/lost tracking once persistence is added

---

## Key Features

- Multi-agent pipeline (signal → company → product → scoring)
- Early-exit filtering for non-industrial inputs
- HPCL product inference (Bitumen, Fuels, Lubricants, solvents, etc.)
- Rule-based scoring with urgency and next-action suggestions
- REST API with OpenAPI / Swagger documentation
- Pydantic-validated request and response models

---

## System Architecture

```mermaid
flowchart LR
    A[Raw Text Input] --> B[FastAPI /analyze]
    B --> C[Signal Agent]
    C -->|non-industrial| D[Ignored Response]
    C -->|industrial| E[Company Agent]
    E --> F[Product Agent]
    F --> G[Scoring Agent]
    G --> H[Structured Lead JSON]
```




| Component         | Role                                                                  |
| ----------------- | --------------------------------------------------------------------- |
| **Signal Agent**  | LLM classifier — industrial vs noise, signal type                     |
| **Company Agent** | LLM extraction — company, industry, state, activity                   |
| **Product Agent** | LLM mapping — HPCL products, reasons, confidence                      |
| **Scoring Agent** | Deterministic rules — score, urgency, region, next action             |
| **Feedback stub** | Records outcome intent (`won` / `lost` / `pending`) — persistence TBD |


---

## Tech Stack


| Layer           | Technology                    |
| --------------- | ----------------------------- |
| API             | FastAPI, Uvicorn              |
| AI              | OpenAI API (GPT-4o default)   |
| Agentic pattern | Modular single-purpose agents |
| Validation      | Pydantic                      |
| Config          | python-dotenv                 |


---

## Workflow

1. Client sends raw text to `POST /analyze`
2. **Signal agent** decides if the text is an industrial opportunity
3. If not industrial → return `status: ignored` (pipeline stops)
4. **Company agent** extracts organization and location context
5. **Product agent** infers relevant HPCL products and confidence
6. **Scoring agent** computes score, urgency, region, and next action
7. API returns a structured lead JSON response
8. Optional: `POST /feedback/{lead_id}` records sales outcome (stub today)

---

## Project Structure

```text
HPCL_Proj/
├── backend/
│   ├── agents/           # Pipeline agents (signal, company, product, scoring, feedback)
│   ├── utils/            # LLM JSON runner and region mappings
│   ├── main.py           # FastAPI app and endpoints
│   └── llm_client.py     # OpenAI client
├── requirements.txt
├── .env                  # API keys (not committed)
└── .HPCL/                # Project virtual environment
```

---

## Quick Start

**Prerequisites:** Python 3.9+, OpenAI API key

```bash
git clone https://github.com/SwayamAg/HPCL.git
cd HPCL_Proj
python -m venv .HPCL
```

**Windows (PowerShell):**

```powershell
.\.HPCL\Scripts\python.exe -m pip install -r requirements.txt
```

Create `.env` in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4o
```

**Run the API:**

```powershell
.\.HPCL\Scripts\python.exe -m uvicorn backend.main:app --reload
```

Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to test endpoints interactively.

> Use `.HPCL/bin/python` on macOS/Linux instead of `.HPCL\Scripts\python.exe`.

---

## API Overview


| Method | Endpoint                         | Purpose                           |
| ------ | -------------------------------- | --------------------------------- |
| `GET`  | `/`                              | API info and usage hints          |
| `POST` | `/analyze`                       | Run full lead extraction pipeline |
| `POST` | `/feedback/{lead_id}?status=won` | Record lead outcome (stub)        |


Full request/response schemas: **Swagger UI** at `/docs` when the server is running.

---

## Example Input & Output

**Input**

```json
{
  "raw_input": "Gujarat State Highways Authority invited tenders for bituminous resurfacing of NH-8."
}
```

**Output (industrial signal)**

```json
{
  "status": "success",
  "message": "Lead extracted successfully.",
  "lead": {
    "company_name": "Gujarat State Highways Authority",
    "products": ["Bitumen"],
    "score": 145,
    "urgency": "High",
    "assigned_region": "Ahmedabad DS Region",
    "signal_type": "tender"
  }
}
```

Non-industrial text returns `{ "status": "ignored", "message": "Not an industrial signal. No lead created." }`.

---

## Security & Limitations

**Security**

- API keys loaded from `.env` (never committed)
- Input validation via Pydantic models
- CORS enabled for all origins (suitable for dev; restrict in production)

**Limitations**

- Requires live OpenAI API access — latency and cost scale with usage
- Region mapping covers a limited set of Indian states (others fall back to a default region)
- Feedback endpoint is a no-op stub — no database persistence yet
- No authentication on API endpoints (add before production deployment)
- LLM outputs may vary; invalid JSON is retried but not guaranteed

---

## Future Improvements

- PostgreSQL (or similar) for lead and feedback persistence
- Authentication and rate limiting on public endpoints
- Docker Compose for one-command local deployment
- Expand region mappings and product catalog rules
- Batch ingestion for news feeds and tender portals
- Monitoring and structured logging for agent failures

---

## Author

**Swayam Agarwal**

- GitHub: [@SwayamAg](https://github.com/SwayamAg)
- Email: [swayamagarwal19@gmail.com](mailto:swayamagarwal19@gmail.com)

---

## License

No `LICENSE` file is included in this repository yet. Contact the author before redistribution or commercial use.