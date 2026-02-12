# AI Scoring Plan (Prototype + Future)

## Prototype Decision (API-Based)

For the university prototype, use the **OpenAI API** for post-submission scoring (risk/credibility signals and priority suggestions) instead of training models.

- Faster to implement for a prototype
- Admin override remains required with audit logging
- If the API is not available, use a fallback mode (rule-based or mocked scoring) so the demo remains cost-free

Self-trained multilingual models can be revisited later if needed.

## Recommended ML direction (Sinhala + Tamil + English, no external APIs)

## Future Option: Self-Trained Multilingual Model

### 1) Use one strong multilingual base, then fine-tune for your tasks

- **Base encoder model (recommended):**
  - **XLM-RoBERTa** (good multilingual coverage; commonly used for tri-lingual classification)
  - Alternatives:
    - **mDeBERTa-v3** (often strong, if you can manage compute)
    - **IndicBERT v2** (good for Indic languages; Tamil covered well, Sinhala support varies—test first)
- **Why encoder-first:** Your tasks (fake/scam detection, risk, priority) are mostly **classification / scoring**, which encoders handle efficiently and can run on-prem.

### 2) Split into “multi-head” model (one model, multiple outputs)

Train **one shared encoder** with multiple heads:

- **Head A: Complaint category** (gov/civil/private + subcategories later)
- **Head B: Priority score** (Low/Medium/High/Critical or continuous 0–1)
- **Head C: Risk / fraud / malicious likelihood** (0–1 + label)
- **Head D: Evidence quality score** (based on attachments metadata + optional content analysis)

This is better than separate models initially because:

- Shared language understanding improves overall performance.
- Easier deployment + consistent behavior across features.

---

## How to model “fake/scam” and “risk” properly (important)

### 3) Don’t try to predict “truth”; predict *actionable review signals*

Instead of “fake vs real”, use labels like:

- **Malicious / spam / harassment**
- **Low credibility** (missing details, contradictory info, repeated copy-paste)
- **Needs verification** (serious claim but insufficient evidence)
- **Likely credible** (consistent, specific, with evidence)

Then your workflow becomes:

- High-risk + low-credibility → **human review first**
- High-risk + credible/evidence → **fast-track to DS/District** (or investigators)
- Low-risk + low-credibility → **rate limit / deprioritize**

---

## Priority identification (your new GS rule included)

### 4) Priority model inputs (features)

- **Text features (from multilingual encoder):**
  - Severity phrases (bribery, threats, violence, fraud amounts, time urgency)
  - Mentioned entity type (GS, DS, police, hospital, etc.)
  - Repetition/duplicate similarity score
- **Structured features:**
  - **Complaint target level** (if target is GS → routed to DS)
  - **Evidence present?** (image/video/audio/doc)
  - **Evidence “validity” flags** (file type ok, not corrupted, duration > X, etc.)
  - Location tiers (District/DS/GN), department availability in district
  - Past complaint volume from that area (hotspot signal)

### 5) Implement your rule as a *hard rule + ML refinement*

For GS-targeted complaints:

- **If text-only:** base priority stays normal/low (and show “may take time”)
- **If valid evidence attached:** bump priority at DS queue

Do this as:

- **Rule-based override** for minimum guarantees (policy)
- **ML model** for nuanced prioritization within that policy

That prevents the model from accidentally violating your intended safety policy.

---

## Data strategy (the biggest success factor)

### 6) Data sources you can build without external APIs

- **Internal historical complaints** (once you have data)
- **Synthetic bootstrapping (Phase 0):**
  - Write 200–500 example complaints per language across categories + severities
  - Include adversarial spam examples (insults, repeated text, nonsense, propaganda)
- **Human labeling by a small reviewer team** (even 2–5 people is enough to start)

### 7) Labeling schema (simple but powerful)

For each complaint:

- **Language** (si/ta/en, or “mixed”)
- **Category**
- **Priority** (L/M/H/C)
- **Credibility signal** (credible / needs verification / low credibility / malicious)
- **Reason codes** (checkbox style):
  - “No location”
  - “No actionable detail”
  - “Duplicate”
  - “Has evidence”
  - “Targets officer (GS/DS/…)”
  - “SLA-critical topic (health/safety/etc.)”

Reason codes help you:

- Train explainable models
- Generate user/admin-facing explanations (“priority increased because evidence provided”)

---

## Evaluation (what “good” looks like)

### 8) Metrics to track

- **Priority model:** macro-F1 + “critical recall” (don’t miss critical)
- **Risk model:** precision/recall at chosen threshold + false-positive rate (to avoid silencing real users)
- **Per-language breakdown:** metrics separately for Sinhala/Tamil/English
- **Fairness checks:** does one language get consistently lower priority?

---

## Deployment with API (Prototype)

- Run a backend scoring component that calls the OpenAI API after submission
- Store only the scoring outputs needed for workflow (scores/labels/reason codes)
- Never hardcode API keys; load from environment variables
- Keep a fallback scorer for cost-free demos and testing

## Workflow Integration Decisions

### Post-Submission Scoring (Non-Blocking)

- ML scoring must run **after the complaint is submitted**.
- The submission flow must never be blocked by model availability or model latency.
- Recommended approach:
  - On complaint submission, store the complaint and return the Complaint ID immediately.
  - Enqueue an async job to compute `risk_score`, `priority`, and `routing_suggestion`.
  - Update the complaint record with ML outputs and move it to the correct review/assignment queue.

### Admin Override (Required)

- Admins must be able to override:
  - Priority (Low/Medium/High/Critical)
  - Risk/credibility labels
  - Routing suggestions (when policy allows)

- Every override must require:
  - Override reason (structured reason code + optional note)
  - Timestamp and admin identity
  - Before/after values

- Overrides must be written to the audit trail.

### 9) Practical architecture (Gov/on-prem friendly)

- Run models as an internal service (e.g., **Python FastAPI** or **Java inference via ONNX**):
  - Store the model weights inside your infra
  - Expose endpoints like:
    - `POST /scoreComplaint` → returns `risk_score`, `priority`, `routing_suggestion`, `reason_codes`

- Convert trained models to **ONNX** for faster inference and easier deployment.
- Keep a **human-in-the-loop** stage for:
  - High risk claims
  - Complaints against officers (GS/DS) with major impact

---

## If you want “multiple models”, here’s the best split

### 10) Suggested model set (if you don’t want one multi-head model)

- **Model 1:** Language + Toxic/Abuse/Spam filter (fast, cheap)
- **Model 2:** Category + Department routing classifier
- **Model 3:** Priority scorer (text + structured features)
- **Model 4:** Duplicate detector (embedding similarity search)

## Status

- This plan now assumes ML scoring is **post-submission (async)** and that **admins can override** model outputs with full audit logging.
