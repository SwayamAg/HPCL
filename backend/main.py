from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, ValidationError

from backend.agents.signal_agent import run_signal_agent
from backend.agents.company_agent import run_company_agent
from backend.agents.product_agent import run_product_agent
from backend.agents.scoring_agent import run_scoring_agent
from backend.agents.feedback_agent import store_feedback

app = FastAPI(
    title="HPCL Lead Pipeline API",
    description="Submit raw text to get structured lead analysis. Non-industrial signals are ignored.",
    version="1.0.0",
)

# CORS: allow all origins (no domain blocks)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------- Request / Response models ----------

class RawInput(BaseModel):
    """Raw text input from user (news, tender notice, etc.). Accepts 'raw_input' or 'text'."""

    raw_input: str = Field(..., min_length=1, description="Raw text to analyze")

    @classmethod
    def model_validate(cls, obj):
        # Accept either "raw_input" or "text" in JSON body
        if isinstance(obj, dict):
            raw = obj.get("raw_input") or obj.get("text")
            if raw is not None:
                obj = {"raw_input": raw if isinstance(raw, str) else str(raw)}
        return super().model_validate(obj)


class LeadOutput(BaseModel):
    """Structured lead output returned when signal is industrial."""
    company_name: str
    industry: str
    state: str
    activity: str
    products: list[str]
    reasons: list[str]
    confidence: int
    score: int
    urgency: str
    assigned_region: str
    next_action: str
    signal_type: str


class PipelineSuccessResponse(BaseModel):
    status: str = "success"
    message: str = "Lead extracted successfully."
    lead: LeadOutput


class PipelineIgnoredResponse(BaseModel):
    status: str = "ignored"
    message: str = "Not an industrial signal. No lead created."


class FeedbackResponse(BaseModel):
    msg: str = "Feedback recorded"


# ---------- Endpoints ----------

@app.get("/")
def root():
    """API info and usage."""
    return {
        "api": "HPCL Lead Pipeline",
        "docs": "/docs",
        "analyze": "POST /analyze with body: {\"raw_input\": \"your text here\"}",
        "feedback": "POST /feedback/{lead_id}?status=won|lost|pending",
    }


@app.post(
    "/analyze",
    response_model=None,
    responses={
        200: {
            "description": "Lead extracted (industrial) or signal ignored (non-industrial).",
            "content": {
                "application/json": {
                    "examples": {
                        "lead": {
                            "summary": "Industrial lead",
                            "value": {
                                "status": "success",
                                "message": "Lead extracted successfully.",
                                "lead": {
                                    "company_name": "Sharma Infra Ltd",
                                    "industry": "Infrastructure",
                                    "state": "Rajasthan",
                                    "activity": "Highway construction",
                                    "products": ["Bitumen"],
                                    "reasons": ["Road construction"],
                                    "confidence": 85,
                                    "score": 85,
                                    "urgency": "High",
                                    "assigned_region": "North",
                                    "next_action": "Call procurement",
                                    "signal_type": "tender",
                                },
                            },
                        },
                        "ignored": {
                            "summary": "Non-industrial",
                            "value": {
                                "status": "ignored",
                                "message": "Not an industrial signal. No lead created.",
                            },
                        },
                    }
                }
            },
        },
    },
)
def analyze(data: RawInput):
    """
    Accept raw text input and return structured lead output.

    - **Industrial signal**: Returns full lead (company, products, score, urgency, next action).
    - **Non-industrial signal**: Returns status `ignored` with a short message.
    """
    raw_text = data.raw_input.strip()
    if not raw_text:
        raise HTTPException(status_code=400, detail="raw_input cannot be empty.")

    try:
        # -------- Signal agent --------
        signal = run_signal_agent(raw_text)
        if not signal.industrial:
            return PipelineIgnoredResponse()

        # -------- Company, product, scoring --------
        company = run_company_agent(raw_text)
        product = run_product_agent(raw_text)
        scoring = run_scoring_agent(
            signal.signal_type,
            company.state,
            product.confidence,
        )

        lead = LeadOutput(
            company_name=company.company_name,
            industry=company.industry,
            state=company.state,
            activity=company.activity,
            products=product.products,
            reasons=product.reasons,
            confidence=product.confidence,
            score=scoring["score"],
            urgency=scoring["urgency"],
            assigned_region=scoring["assigned_region"],
            next_action=scoring["next_action"],
            signal_type=signal.signal_type,
        )

        return PipelineSuccessResponse(lead=lead)
    except (ValueError, ValidationError) as e:
        # LLM returned invalid JSON or schema mismatch
        raise HTTPException(
            status_code=503,
            detail="Analysis temporarily failed (invalid model output). Please retry.",
        ) from e
    except Exception as e:
        # e.g. missing env vars, Azure API errors, network
        raise HTTPException(
            status_code=503,
            detail="Analysis service unavailable. Check API keys and network.",
        ) from e


@app.post("/feedback/{lead_id}", response_model=FeedbackResponse)
def feedback(lead_id: int, status: str):
    """Record feedback for a lead (e.g. won, lost, pending)."""
    store_feedback(lead_id, status)
    return FeedbackResponse()
