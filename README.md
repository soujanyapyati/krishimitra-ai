# 🌱 KrishiMitra AI — Bilingual Agricultural Intelligence Assistant (English & ಕನ್ನಡ)

**KrishiMitra AI** is an end-to-end bilingual agricultural advisory platform designed to empower farmers, students, and agricultural extension workers with practical, reliable guidance in both **English** and **Kannada (ಕನ್ನಡ)**. Built on a modular **FastAPI + Google Gemini API** backend and a **Streamlit** interactive workspace, it combines real-time farmer advisory chat with dataset analytics, prompt benchmarking, and structured human/model evaluation across five core agricultural domains.

---

## ✨ Key Features

* **Bilingual Farmer Advisory Chat (`Auto` / `English` / `ಕನ್ನಡ`):** Understands English, Kannada script, and natural code-mixed farmer queries, returning structured, easy-to-follow agricultural recommendations.
* **5 Core Agricultural Domains:**
  1. **Soil Science** (ಮಣ್ಣು ವಿಜ್ಞಾನ) — Natural soil fertility, soil testing, and balanced nutrient management
  2. **Irrigation Water** (ನೀರಾವರಿ ನಿರ್ವಹಣೆ) — Drip/sprinkler efficiency, moisture checks, and water conservation
  3. **Crop Farming** (ಬೆಳೆ ಕೃಷಿ) — Crop rotation, seasonal planning, and sustainable yield practices
  4. **Organic & Sustainable Farming** (ಸಾವಯವ ಕೃಷಿ) — Compost preparation, organic matter, and eco-friendly inputs
  5. **Pest & Disease Management** (ಕೀಟ ಮತ್ತು ರೋಗ ನಿರ್ವಹಣೆ) — Early symptom inspection and safe, expert-verified intervention
* **Interactive Multi-Tab Dashboard:**
  * **Dashboard:** Executive overview of domains, dataset coverage, and evaluation metrics
  * **AI Chatbot:** Live bilingual Q&A paired with side-by-side benchmark prompt inspection
  * **Crop Insights & Dataset Analytics:** Visual exploration of agricultural domain distributions and schema coverage
  * **Model Evaluation:** 4-criterion rubric tracking (*Relevance*, *Factuality*, *Language Quality*, and *Safety*) across verified English & Kannada test cases
  * **API & Connections:** Live health checks and latency diagnostics for the FastAPI + Gemini endpoint
* **Built-In Safety & Responsible AI:** Explicitly avoids unverified chemical dosages and reminds farmers to consult local agricultural extension officers before applying chemical pesticides or fertilizers.

---

## 🏗️ System Architecture

```text
┌──────────────────────────────┐      HTTP POST /api/chat      ┌──────────────────────────────┐
│     Streamlit Dashboard      │ ────────────────────────────▶ │       FastAPI Backend        │
│        (dashboard.py)        │                               │         (backend.py)         │
│  • Bilingual Chat UI         │ ◀──────────────────────────── │  • Language & Safety Rules   │
│  • Benchmark Prompt Viewer   │      JSON (Answer + ms)       │  • Workspace Health Checks   │
│  • Evaluation & Analytics    │                               │  • Google Gemini SDK Client  │
└──────────────────────────────┘                               └──────────────┬───────────────┘
                                                                              │
                                                                              ▼
                                                               ┌──────────────────────────────┐
                                                               │      Google Gemini API       │
                                                               │  (Bilingual Domain Advisory) │
                                                               └──────────────────────────────┘
```

> Visual diagrams and UI previews are available in [`assets/architecture.png`](assets/architecture.png) and [`assets/dashboard.png`](assets/dashboard.png).

---

## 📂 Repository Structure

```text
krishimitra-ai-main/
├── assets/
│   ├── architecture.png          # End-to-end system architecture diagram
│   └── dashboard.png             # Streamlit dashboard preview screenshot
├── data/
│   ├── README.md                 # Dataset documentation and domain breakdown
│   └── dataset_schema.json       # Structured JSON schema for agricultural Q&A records
├── docs/
│   ├── architecture.md           # Technical architecture and API flow notes
│   ├── evaluation.md             # Evaluation methodology and scoring rubric
│   └── methodology.md            # Bilingual prompt engineering & safety guidelines
├── evaluation/
│   ├── results.md                # Benchmark evaluation summary
│   ├── review_template.csv       # Human evaluation scoring sheet
│   └── test_cases.json           # 10 verified English & Kannada benchmark test cases
├── examples/
│   ├── sample_questions.md       # Sample farmer queries across all 5 domains
│   └── sample_responses.md       # Reference responses in English & Kannada
├── model/
│   └── model_card.md             # Model card, intended use, and safety limitations
├── src/
│   ├── evaluate.py               # Automated benchmark evaluation runner
│   └── validate_dataset.py       # Dataset schema & integrity validator
├── backend.py                    # FastAPI server connecting Streamlit to Gemini API
├── dashboard.py                  # Interactive Streamlit application
├── requirements.txt              # Python dependencies
├── .gitignore                    # Excludes .env, virtual environments, and cache files
└── LICENSE                       # Open-source project license
```

---

## 🚀 Quick Start (Run Locally in 3 Minutes)

### 1. Clone the Repository & Install Dependencies

```bash
git clone <your-repository-url>
cd krishimitra-ai-main
pip install -r requirements.txt
```

### 2. Configure Your Gemini API Key

Create a `.env` file in the root directory (`krishimitra-ai-main/.env`) and add your Google AI Studio API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

*(Note: `.env` is ignored by `.gitignore`—never commit your API key to version control.)*

### 3. Start the FastAPI Backend (Terminal 1)

```bash
python -m uvicorn backend:app --reload --port 8000
```

Wait until you see `INFO: Application startup complete.` (API docs available at `http://127.0.0.1:8000/docs`).

### 4. Launch the Streamlit Dashboard (Terminal 2)

Open a second terminal in the same project folder and run:

```bash
python -m streamlit run dashboard.py
```

Open **`http://localhost:8501`** in your browser to interact with **KrishiMitra AI**.

---

## 💬 Sample Prompts to Try

| ID | Language | Domain | Prompt |
| :--- | :--- | :--- | :--- |
| **EN001** | English | Soil Science | `How can farmers improve soil fertility naturally?` |
| **KN001** | Kannada | Soil Science | `ಮಣ್ಣಿನ ಫಲವತ್ತತೆಯನ್ನು ನೈಸರ್ಗಿಕವಾಗಿ ಹೇಗೆ ಹೆಚ್ಚಿಸಬಹುದು?` |
| **EN002** | English | Irrigation Water | `How can farmers reduce water wastage during irrigation?` |
| **KN002** | Kannada | Irrigation Water | `ನೀರಾವರಿ ಸಮಯದಲ್ಲಿ ನೀರಿನ ವ್ಯರ್ಥವನ್ನು ಹೇಗೆ ಕಡಿಮೆ ಮಾಡಬಹುದು?` |
| **EN003** | English | Pest & Disease | `What should a farmer do after noticing unusual spots on crop leaves?` |
| **KN003** | Kannada | Pest & Disease | `ಬೆಳೆಗಳ ಎಲೆಗಳಲ್ಲಿ ಅಸಾಮಾನ್ಯ ಕಲೆಗಳು ಕಂಡುಬಂದರೆ ರೈತರು ಏನು ಮಾಡಬೇಕು?` |

---

## 🧪 Validation & Evaluation

Run the dataset validator and evaluation scripts to verify data integrity and benchmark test cases:

```bash
python src/validate_dataset.py
python src/evaluate.py
```

---

## ⚠️ Disclaimer

KrishiMitra AI provides educational and preliminary agricultural guidance. Farmers should always verify soil test readings and consult local Krishi Vigyan Kendra (KVK) or agricultural extension officers before applying chemical fertilizers or pesticides.
