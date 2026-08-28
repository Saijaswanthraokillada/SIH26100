# 🏛️ Tender Compliance Verification System

**AI-powered Government Procurement Compliance Engine** — Built for Smart India Hackathon 2026

> Automatically extract tender requirements, verify bidder documents, and compute qualification status using AI.

---

## 🎯 Problem Statement

Government procurement involves evaluating hundreds of bids against complex tender requirements. Manual verification is:
- **Time-consuming** — hours per tender
- **Error-prone** — human oversight on numerical thresholds
- **Inconsistent** — different evaluators interpret differently

## 💡 Our Solution

An AI-powered system that automates the entire compliance verification pipeline:

1. **Upload Tender Document** → AI extracts all explicit requirements
2. **Upload Bidder Documents** → AI verifies each requirement against evidence
3. **Instant Results** → Compliance dashboard with per-requirement verdicts

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Frontend (HTML/JS)                    │
│              Upload · Results Dashboard                  │
└──────────────────────┬──────────────────────────────────┘
                       │ REST API
┌──────────────────────▼──────────────────────────────────┐
│                FastAPI Backend                            │
│                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌───────────────┐ │
│  │ PDF Reader   │→│ Requirement  │→│  Verification  │ │
│  │ (PyPDF2)     │  │ Extractor    │  │  Engine        │ │
│  └──────────────┘  │ (Gemini AI)  │  │  (Gemini AI)  │ │
│                    └──────────────┘  └───────────────┘ │
│                         │                  │             │
│                    ┌────▼──────┐    ┌──────▼──────────┐ │
│                    │ Normalizer│    │ Qualification   │ │
│                    └───────────┘    │ Engine          │ │
│                                     └─────────────────┘ │
└─────────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

```bash
# 1. Clone and setup
pip install -r requirements.txt

# 2. Configure API key
cp .env.example .env
# Edit .env and add your Gemini API key

# 3. Run the server
python app.py

# 4. Open browser
# → http://localhost:8000
```

---

## 📁 Project Structure

```
├── app.py                      # FastAPI server + API routes
├── main.py                     # CLI entry point
├── requirement_extractor.py    # AI-powered tender requirement extraction
├── requirement_normalizer.py   # Normalizes extracted requirements
├── verification_engine.py      # AI-powered bidder document verification
├── qualification_engine.py     # Computes bidder qualification status
├── document_reader.py          # PDF / text document parser
├── static/
│   └── index.html              # Frontend UI
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🧪 How It Works

### Pipeline

1. **Document Reading** — Extracts text from uploaded PDF or text files
2. **Requirement Extraction** — Gemini AI analyzes the tender and extracts explicit requirements with categories, conditions, and source pages
3. **Normalization** — Structures requirements into a standard format with verification placeholders
4. **Verification** — Gemini AI checks each requirement against bidder documents, producing COMPLIANT / NON_COMPLIANT / REVIEW / PENDING verdicts
5. **Qualification** — Aggregates results into an overall qualification status

### Status Definitions

| Status | Meaning |
|--------|---------|
| `COMPLIANT` | Bidder clearly satisfies the requirement |
| `NON_COMPLIANT` | Bidder explicitly fails the requirement |
| `REVIEW` | Evidence missing or ambiguous — needs manual check |
| `PENDING` | Requirement is to be fulfilled at a later stage |

---

## 🛠️ Tech Stack

- **Backend:** Python, FastAPI, Uvicorn
- **AI Engine:** Google Gemini (gemini-3.5-flash-lite)
- **PDF Processing:** PyPDF2
- **Frontend:** Vanilla HTML/CSS/JS (no framework — fast to build)

---

## 📄 License

Built for SIH 2026. Use freely for hackathon purposes.
