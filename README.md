# ⚡ DataForge AI

> 🌐 **Live Demo:** [dataforge-ai-6te5.onrender.com](https://dataforge-ai-6te5.onrender.com) *(Free tier may take ~30–50s to wake on first load)*

Generate realistic, production-ready synthetic datasets in seconds — powered by Groq's ultra-fast LLM inference and a clean Gradio interface.

---

## 🚀 Overview

Getting quality data for testing, demos, or ML prototyping is slow and expensive. DataForge AI solves this by generating realistic synthetic datasets on demand — reviews, support tickets, and more — with full control over sentiment distribution and export formats.

No manual data entry. No scraping. No privacy concerns. Just describe what you need and get structured data instantly.

---

## 🧠 How It Works

```
User selects dataset type + topic + records
              ↓
LLM generates realistic structured data
              ↓
Validator checks every record for quality
              ↓
Data previewed in browser as a table
              ↓
Download as CSV or JSON instantly
```

---

## 📦 Supported Dataset Types

| Type | Fields |
|---|---|
| **Customer Reviews** | product, review, rating, sentiment, country, date |
| **Restaurant Reviews** | cuisine, food/service/ambience ratings, sentiment |
| **Hotel Reviews** | room type, cleanliness/staff/location ratings, sentiment |
| **Support Tickets** | category, priority, issue, resolution status, sentiment |

---

## ⚙️ Key Engineering Decisions

**Structured JSON output** — Every LLM call uses `response_format: json_object` to guarantee valid, parseable JSON every time. No brittle string parsing.

**Prompt engineering per dataset type** — Each dataset type has its own carefully crafted prompt with exact JSON schema, field requirements, and sentiment distribution instructions. The LLM never invents fields or changes the structure.

**Validator layer** — Every generated dataset passes through a validator that checks required fields, record counts, sentiment validity, and empty values before reaching the user. Bad output is caught and reported cleanly.

**Sentiment distribution control** — Users choose between random (natural mix) or custom (exact percentage split). Custom mode calculates exact counts per sentiment and instructs the LLM precisely.

**Clean export pipeline** — Datasets are automatically exported to both CSV and JSON with timestamped filenames, saved to a local `datasets/` folder, and made available for immediate download.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python | Core language |
| Groq API (`openai/gpt-oss-120b`) | Ultra-fast LLM inference |
| OpenAI SDK | API client (pointed at Groq) |
| Gradio | Browser-based UI |
| Pandas | Data preview and table rendering |
| python-dotenv | Secure API key loading |
| CSV + JSON | Export formats |

---

## ▶️ Setup

**1. Get a free Groq API key** at [console.groq.com](https://console.groq.com)

**2. Create a `.env` file** in the project root:

```
GROQ_API_KEY=your_api_key_here
```

**3. Install dependencies:**

```bash
uv venv
.venv\Scripts\activate
uv pip install -r requirements.txt
```

---

## ▶️ Run

```bash
python ui.py
```

Open `http://localhost:7860` in your browser.

---

## 📌 Example Output

Input: `customer_reviews` → `iPhone 16` → `20 records` → `random`

```json
{
    "dataset_type": "customer_reviews",
    "topic": "iPhone 16",
    "total_reviews": 20,
    "reviews": [
        {
            "review_id": 1,
            "product": "iPhone 16",
            "review": "The camera on this phone is absolutely incredible...",
            "rating": 5,
            "sentiment": "Positive",
            "verified_purchase": true,
            "country": "United States",
            "review_date": "2024-11-15"
        }
    ]
}
```

---

## 📊 Validation & Latency Benchmark

Evaluated live across all **4 supported dataset schemas** (10 records per batch, `openai/gpt-oss-120b` via Groq JSON mode, verified by `python eval_validation.py`):

| Metric | Result |
|---|---|
| **Schema Validation Pass Rate** (`validator.py`) | **4 / 4 (100.0%)** |
| **Record Uniqueness** | **40 / 40 (100.0%)** |
| **Mean Generation Latency (10 records)** | **3.95s** |

---

## 💡 What This Project Demonstrates

- Prompt engineering for structured, consistent JSON output
- Schema-driven LLM generation across multiple dataset types
- Output validation layer for production-grade reliability
- Gradio UI for non-technical users — no code required
- Clean export pipeline (CSV + JSON with timestamps)
- Sentiment distribution control via custom prompt injection
- Secure API key management with .env

---

## 🔮 Future Improvements

- Add streaming so users see progress during generation
- Add caching so repeated requests return instantly
- Support more dataset types (e-commerce, healthcare, finance)
- Add data quality scoring per generated record
- Increase record limit with chunked generation strategy

---

## 📌 Notes

- Keep records between 10-30 for best consistency
- Never commit your `.env` file — it is listed in `.gitignore`
- Generated datasets are saved locally in the `datasets/` folder
- Groq free tier is sufficient for all testing and demo use cases

---

## 👨‍💻 Author

Vishruth — built as part of learning practical LLM engineering.
Sixth project in a series exploring real-world LLM application patterns.