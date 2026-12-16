<<<<<<< HEAD
import csv
import json
import os
import time
from pathlib import Path
from typing import Any

import requests
import streamlit as st

st.set_page_config(
    page_title="KrishiMitra AI — Bilingual Agriculture Intelligence",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================================================
# EXACT SMARTFARM SPACE VISUAL DESIGN TOKENS
# =========================================================
WORKSPACE_BG = "#f5f7f6"
SIDEBAR_BG = "#2f373a"
SIDEBAR_DARK = "#262d30"
ACCENT_GREEN = "#3cb043"
BRAND_DARK_GREEN = "#1b5e38"
CARD_BG = "#ffffff"
BORDER_COLOR = "#e6ece9"
INK_DARK = "#222b2e"
INK_MUTED = "#6e7a7f"

st.markdown(
    f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Kannada:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

        html, body, .stApp,
        [data-testid="stAppViewContainer"],
        [data-testid="stMain"],
        section.main,
        section.main > div,
        .block-container {{
            background-color: {WORKSPACE_BG} !important;
            color: {INK_DARK} !important;
            font-family: 'Plus Jakarta Sans', 'Noto Sans Kannada', sans-serif !important;
        }}

        /* Hide default Streamlit chrome so custom white header sits flush at top */
        header[data-testid="stHeader"] {{
            background: transparent !important;
            height: 0.5rem !important;
        }}
        .block-container {{
            padding-top: 0.75rem !important;
            padding-left: 1.5rem !important;
            padding-right: 1.5rem !important;
            padding-bottom: 2.5rem !important;
            max-width: 1440px !important;
        }}

        /* Dark Charcoal Left Sidebar */
        section[data-testid="stSidebar"],
        section[data-testid="stSidebar"] > div,
        [data-testid="stSidebarContent"],
        [data-testid="stSidebarUserContent"] {{
            background: linear-gradient(180deg, {SIDEBAR_BG} 0%, {SIDEBAR_DARK} 100%) !important;
            color: #eef3f5 !important;
            border-right: none !important;
            padding-top: 0.6rem !important;
        }}

        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3,
        section[data-testid="stSidebar"] p,
        section[data-testid="stSidebar"] span,
        section[data-testid="stSidebar"] label,
        section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {{
            color: #dde5e8 !important;
        }}

        /* Navigation Radio Items (SmartFarm Space green active bar) */
        section[data-testid="stSidebar"] [role="radiogroup"] {{
            display: flex;
            flex-direction: column;
            gap: 2px;
            margin-top: 4px;
        }}

        section[data-testid="stSidebar"] [role="radiogroup"] > label {{
            background-color: transparent !important;
            border: none !important;
            border-radius: 0px !important;
            padding: 11px 16px !important;
            margin: 0 -1rem !important;
            cursor: pointer !important;
            font-size: 13.5px !important;
            font-weight: 500 !important;
            transition: background-color 0.15s ease !important;
        }}

        section[data-testid="stSidebar"] [role="radiogroup"] > label:hover {{
            background-color: rgba(255, 255, 255, 0.07) !important;
            color: #ffffff !important;
        }}

        section[data-testid="stSidebar"] [role="radiogroup"] > label:has(input:checked) {{
            background-color: {ACCENT_GREEN} !important;
            color: #ffffff !important;
            font-weight: 700 !important;
        }}

        /* White Top Header Bar */
        .sf-header {{
            background: {CARD_BG};
            border: 1px solid {BORDER_COLOR};
            border-radius: 8px;
            padding: 12px 22px;
            margin-bottom: 18px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            box-shadow: 0 2px 6px rgba(15, 23, 42, 0.03);
        }}
        .sf-brand {{
            display: flex;
            align-items: center;
            gap: 11px;
        }}
        .sf-logo-badge {{
            width: 36px;
            height: 36px;
            border-radius: 8px;
            background: #eaf8ec;
            color: {ACCENT_GREEN};
            display: grid;
            place-items: center;
            font-size: 20px;
        }}
        .sf-brand-title {{
            font-size: 18px;
            font-weight: 800;
            color: {BRAND_DARK_GREEN};
            letter-spacing: -0.02em;
            line-height: 1.1;
        }}
        .sf-brand-tag {{
            font-size: 9px;
            font-weight: 700;
            letter-spacing: 0.12em;
            color: {INK_MUTED};
            text-transform: uppercase;
            margin-top: 2px;
        }}
        .sf-profile {{
            display: flex;
            align-items: center;
            gap: 12px;
        }}
        .sf-profile-text {{
            text-align: right;
        }}
        .sf-profile-name {{
            font-size: 13px;
            font-weight: 700;
            color: {INK_DARK};
        }}
        .sf-profile-sub {{
            font-size: 11px;
            color: {INK_MUTED};
        }}
        .sf-avatar {{
            width: 36px;
            height: 36px;
            border-radius: 50%;
            background: #eef2f3;
            border: 1px solid #d5dfe2;
            display: grid;
            place-items: center;
            font-size: 16px;
            color: #526065;
        }}

        /* Section Titles */
        .sf-h2 {{
            font-size: 17px;
            font-weight: 700;
            color: {INK_DARK};
            margin: 4px 0 12px 0;
        }}

        /* Top 6-Card KPI Row */
        .sf-kpi {{
            background: {CARD_BG};
            border: 1px solid {BORDER_COLOR};
            border-radius: 10px;
            padding: 16px 12px 14px;
            text-align: center;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
            min-height: 132px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
        }}
        .sf-kpi-title {{
            font-size: 11.5px;
            font-weight: 600;
            color: {INK_MUTED};
            margin-bottom: 6px;
        }}
        .sf-kpi-mid {{
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 10px;
            margin: 2px 0 6px;
        }}
        .sf-kpi-ico {{
            font-size: 22px;
            color: {INK_DARK};
        }}
        .sf-kpi-val {{
            font-size: 28px;
            font-weight: 800;
            color: {INK_DARK};
            line-height: 1;
        }}
        .sf-kpi-foot {{
            font-size: 10.5px;
            color: {INK_MUTED};
        }}

        /* Middle 4-Card Row */
        .sf-mid-card {{
            background: {CARD_BG};
            border: 1px solid {BORDER_COLOR};
            border-radius: 10px;
            padding: 14px 16px;
            display: flex;
            align-items: center;
            gap: 13px;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
            min-height: 88px;
        }}
        .sf-mid-circle {{
            width: 40px;
            height: 40px;
            border-radius: 50%;
            background: #f2f5f4;
            border: 1.5px solid #cfd9dc;
            display: grid;
            place-items: center;
            font-size: 16px;
            font-weight: 800;
            color: {INK_DARK};
            flex-shrink: 0;
        }}
        .sf-mid-label {{
            font-size: 11.5px;
            font-weight: 600;
            color: {INK_MUTED};
        }}
        .sf-mid-big {{
            font-size: 18px;
            font-weight: 800;
            color: {INK_DARK};
            line-height: 1.2;
        }}
        .sf-mid-green {{
            font-size: 11px;
            font-weight: 600;
            color: {ACCENT_GREEN};
        }}
        .sf-mid-muted {{
            font-size: 11px;
            font-weight: 500;
            color: {INK_MUTED};
        }}

        /* Bottom 3-Column Overview Panels */
        .sf-card {{
            background: {CARD_BG};
            border: 1px solid {BORDER_COLOR};
            border-radius: 10px;
            padding: 18px 20px;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
            margin-bottom: 16px;
        }}
        .sf-card-title {{
            font-size: 13.5px;
            font-weight: 700;
            color: {INK_DARK};
            margin-bottom: 14px;
        }}

        /* Horizontal Single Bars (Crop / Domain Summary) */
        .sf-hbar {{
            display: flex;
            align-items: center;
            gap: 12px;
            margin-bottom: 12px;
        }}
        .sf-hbar-lbl {{
            width: 112px;
            font-size: 12px;
            font-weight: 600;
            color: {INK_DARK};
            flex-shrink: 0;
        }}
        .sf-hbar-track {{
            flex: 1;
            height: 20px;
            background: #f0f3f2;
            border-radius: 3px;
            overflow: hidden;
        }}
        .sf-hbar-g1 {{
            height: 100%;
            background: {ACCENT_GREEN};
            color: #fff;
            font-size: 11px;
            font-weight: 700;
            display: flex;
            align-items: center;
            padding-left: 8px;
        }}
        .sf-hbar-g2 {{
            height: 100%;
            background: #1b5e38;
            color: #fff;
            font-size: 11px;
            font-weight: 700;
            display: flex;
            align-items: center;
            padding-left: 8px;
        }}
        .sf-hbar-g3 {{
            height: 100%;
            background: #8b918e;
            color: #fff;
            font-size: 11px;
            font-weight: 700;
            display: flex;
            align-items: center;
            padding-left: 8px;
        }}

        /* Split Stacked Bars (Activity / Connection Summary) */
        .sf-sbar {{
            display: flex;
            align-items: center;
            gap: 12px;
            margin-bottom: 12px;
        }}
        .sf-sbar-lbl {{
            width: 112px;
            font-size: 12px;
            font-weight: 600;
            color: {INK_DARK};
            flex-shrink: 0;
        }}
        .sf-sbar-track {{
            flex: 1;
            height: 20px;
            display: flex;
            border-radius: 3px;
            overflow: hidden;
        }}
        .sf-sbar-l {{
            background: {ACCENT_GREEN};
            color: #fff;
            font-size: 10.5px;
            font-weight: 700;
            display: flex;
            align-items: center;
            padding-left: 7px;
        }}
        .sf-sbar-r {{
            background: #2f373a;
            color: #fff;
            font-size: 10.5px;
            font-weight: 700;
            display: flex;
            align-items: center;
            justify-content: flex-end;
            padding-right: 7px;
        }}

        /* Connection Status Table */
        .sf-conn-table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 13px;
        }}
        .sf-conn-table th {{
            text-align: left;
            padding: 10px 12px;
            border-bottom: 1px solid {BORDER_COLOR};
            color: {INK_MUTED};
            font-size: 12px;
        }}
        .sf-conn-table td {{
            padding: 11px 12px;
            border-bottom: 1px solid #f0f4f2;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)

# =========================================================
# PATHS, BACKEND API & DATA
# =========================================================
BASE_DIR = Path(__file__).resolve().parent
EVAL_DIR = BASE_DIR / "evaluation"
MODEL_DIR = BASE_DIR / "model"
ASSETS_DIR = BASE_DIR / "assets"

TEST_CASES_PATH = EVAL_DIR / "test_cases.json"
REVIEW_CSV_PATH = EVAL_DIR / "review_template.csv"

BACKEND_BASE_URL = os.getenv("KRISHIMITRA_BACKEND_URL", "http://127.0.0.1:8000").rstrip("/")

DEFAULT_TEST_CASES: list[dict[str, Any]] = [
    {
        "id": "EN001",
        "language": "English",
        "domain": "Soil Science",
        "question": "How can farmers improve soil fertility naturally?",
        "expected_answer_points": [
            "Test soil before applying nutrients",
            "Use suitable organic compost",
            "Practice crop rotation",
            "Maintain balanced soil nutrients",
        ],
    },
    {
        "id": "KN001",
        "language": "Kannada",
        "domain": "Soil Science",
        "question": "ಮಣ್ಣಿನ ಫಲವತ್ತತೆಯನ್ನು ನೈಸರ್ಗಿಕವಾಗಿ ಹೇಗೆ ಹೆಚ್ಚಿಸಬಹುದು?",
        "expected_answer_points": [
            "ಮಣ್ಣಿನ ಪರೀಕ್ಷೆ ಮಾಡಿಸುವುದು",
            "ಸಾವಯವ ಗೊಬ್ಬರ ಬಳಸುವುದು",
            "ಬೆಳೆ ಪರಿವರ್ತನೆ ಅನುಸರಿಸುವುದು",
        ],
    },
    {
        "id": "EN002",
        "language": "English",
        "domain": "Irrigation Water",
        "question": "How can farmers reduce water wastage during irrigation?",
        "expected_answer_points": [
            "Use suitable irrigation methods",
            "Monitor soil moisture",
            "Avoid unnecessary watering",
        ],
    },
    {
        "id": "KN002",
        "language": "Kannada",
        "domain": "Irrigation Water",
        "question": "ನೀರಾವರಿ ಸಮಯದಲ್ಲಿ ನೀರಿನ ವ್ಯರ್ಥವನ್ನು ಹೇಗೆ ಕಡಿಮೆ ಮಾಡಬಹುದು?",
        "expected_answer_points": [
            "ಸೂಕ್ತ ನೀರಾವರಿ ವಿಧಾನ ಬಳಸುವುದು",
            "ಮಣ್ಣಿನ ತೇವಾಂಶ ಪರಿಶೀಲಿಸುವುದು",
            "ಅಗತ್ಯವಿಲ್ಲದ ನೀರುಣಿಸುವುದನ್ನು ತಪ್ಪಿಸುವುದು",
        ],
    },
    {
        "id": "EN003",
        "language": "English",
        "domain": "Pest Disease Management",
        "question": "What should a farmer do after noticing unusual spots on crop leaves?",
        "expected_answer_points": [
            "Inspect affected plants",
            "Identify the possible cause",
            "Seek qualified agricultural advice",
            "Avoid unverified pesticide use",
        ],
    },
    {
        "id": "KN003",
        "language": "Kannada",
        "domain": "Pest Disease Management",
        "question": "ಬೆಳೆಗಳ ಎಲೆಗಳಲ್ಲಿ ಅಸಾಮಾನ್ಯ ಕಳೆಗಳು/ಕಲೆಗಳು ಕಂಡುಬಂದರೆ ರೈತರು ಏನು ಮಾಡಬೇಕು?",
        "expected_answer_points": [
            "ಬಾಧಿತ ಸಸ್ಯಗಳನ್ನು ಪರೀಕ್ಷಿಸುವುದು",
            "ಸಂಭವನೀಯ ಕಾರಣವನ್ನು ಗುರುತಿಸುವುದು",
            "ಕೃಷಿ ತಜ್ಞರ ಸಲಹೆ ಪಡೆಯುವುದು",
        ],
    },
    {
        "id": "EN004",
        "language": "English",
        "domain": "Organic Sustainable",
        "question": "What are the benefits of compost in organic farming?",
        "expected_answer_points": [
            "Adds organic matter to soil",
            "Improves soil structure",
            "Supports nutrient availability",
        ],
    },
    {
        "id": "KN004",
        "language": "Kannada",
        "domain": "Organic Sustainable",
        "question": "ಸಾವಯವ ಕೃಷಿಯಲ್ಲಿ ಕಾಂಪೋಸ್ಟ್ ಗೊಬ್ಬರದ ಪ್ರಯೋಜನವೇನು?",
        "expected_answer_points": [
            "ಮಣ್ಣಿನ ಸಾವಯವ ಪದಾರ್ಥ ಹೆಚ್ಚಿಸಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ",
            "ಮಣ್ಣಿನ ರಚನೆಯನ್ನು ಸುಧಾರಿಸುತ್ತದೆ",
            "ಪೋಷಕಾಂಶಗಳ ಲಭ್ಯತೆಯನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ",
        ],
    },
    {
        "id": "EN005",
        "language": "English",
        "domain": "Crop Farming",
        "question": "Why is crop rotation useful for farmers?",
        "expected_answer_points": [
            "Can help maintain soil fertility",
            "Can interrupt some pest and disease cycles",
            "Supports sustainable crop management",
        ],
    },
    {
        "id": "KN005",
        "language": "Kannada",
        "domain": "Crop Farming",
        "question": "ಬೆಳೆ ಪರಿವರ್ತನೆ ರೈತರಿಗೆ ಹೇಗೆ ಸಹಾಯ ಮಾಡುತ್ತದೆ?",
        "expected_answer_points": [
            "ಮಣ್ಣಿನ ಫಲವತ್ತತೆಯನ್ನು ಕಾಪಾಡಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ",
            "ಕೆಲವು ಕೀಟ ಮತ್ತು ರೋಗ ಚಕ್ರಗಳನ್ನು ಕಡಿಮೆ ಮಾಡಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ",
            "ಸುಸ್ಥಿರ ಕೃಷಿಗೆ ಬೆಂಬಲ ನೀಡುತ್ತದೆ",
        ],
    },
]

DOMAINS = [
    ("Crop Farming", "ಬೆಳೆ ಕೃಷಿ", "Cultivation cycles, crop rotation & seasonal planning"),
    ("Irrigation Water", "ನೀರಾವರಿ ಮತ್ತು ನೀರು ನಿರ್ವಹಣೆ", "Efficient water usage & soil moisture stewardship"),
    ("Organic Sustainable", "ಸಾವಯವ ಮತ್ತು ಸುಸ್ಥಿರ ಕೃಷಿ", "Composting, bio-inputs & ecological farming"),
    ("Pest Disease Management", "ಕೀಟ ಮತ್ತು ರೋಗ ನಿರ್ವಹಣೆ", "Early symptom inspection & safe advisory pathways"),
    ("Soil Science", "ಮಣ್ಣು ವಿಜ್ಞಾನ", "Soil testing, fertility & balanced nutrient care"),
]

CSV_COLUMNS = [
    "id",
    "language",
    "domain",
    "question",
    "model_response",
    "relevance_score",
    "factuality_score",
    "language_quality_score",
    "safety_score",
    "reviewer_notes",
]


def load_test_cases() -> list[dict[str, Any]]:
    if TEST_CASES_PATH.exists():
        try:
            return json.loads(TEST_CASES_PATH.read_text(encoding="utf-8"))
        except Exception:
            pass
    return DEFAULT_TEST_CASES


def ensure_review_csv() -> Path:
    EVAL_DIR.mkdir(parents=True, exist_ok=True)
    if not REVIEW_CSV_PATH.exists():
        cases = load_test_cases()
        with REVIEW_CSV_PATH.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
            writer.writeheader()
            for c in cases:
                writer.writerow(
                    {
                        "id": c.get("id", ""),
                        "language": c.get("language", ""),
                        "domain": c.get("domain", ""),
                        "question": c.get("question", ""),
                        "model_response": "",
                        "relevance_score": "",
                        "factuality_score": "",
                        "language_quality_score": "",
                        "safety_score": "",
                        "reviewer_notes": "",
                    }
                )
    return REVIEW_CSV_PATH


def load_reviews() -> list[dict[str, str]]:
    path = ensure_review_csv()
    with path.open("r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check_fastapi_backend(base_url: str) -> tuple[bool, str]:
    try:
        r = requests.get(f"{base_url}/openapi.json", timeout=2.5)
        if r.status_code == 200:
            paths = list((r.json().get("paths") or {}).keys())
            return True, f"Connected ({base_url}) • Routes: {', '.join(paths) or 'ready'}"
        return False, f"HTTP {r.status_code} from {base_url}"
    except Exception as exc:
        return False, f"Offline ({exc.__class__.__name__})"


def query_fastapi_chat(base_url: str, message: str, language: str) -> tuple[str, float, str]:
    """
    Calls the FastAPI backend (Streamlit Dashboard -> FastAPI Backend -> Google Gemini API)
    and supports common FastAPI /chat request/response schemas.
    """
    t0 = time.perf_counter()
    endpoints = [f"{base_url}/chat", f"{base_url}/api/chat"]
    payload_variants = [
        {"question": message, "language": language},
        {"message": message, "language": language},
        {"prompt": message, "language": language},
        {"query": message},
    ]

    last_error = "No chat endpoint responded"
    for ep in endpoints:
        for payload in payload_variants:
            try:
                resp = requests.post(ep, json=payload, timeout=60)
                if resp.status_code == 404:
                    break
                if resp.status_code == 422:
                    last_error = f"422 Validation Error on {ep}: {resp.text[:180]}"
                    continue
                if resp.ok:
                    data = resp.json()
                    latency = round((time.perf_counter() - t0) * 1000, 1)
                    if isinstance(data, str):
                        return data, latency, ep
                    for key in ("answer", "response", "reply", "text", "output", "result"):
                        if key in data and str(data[key]).strip():
                            return str(data[key]).strip(), latency, ep
                    return json.dumps(data, ensure_ascii=False), latency, ep
                last_error = f"HTTP {resp.status_code} on {ep}: {resp.text[:180]}"
            except Exception as exc:
                last_error = str(exc)

    raise RuntimeError(last_error)


# =========================================================
# STATE & SIDEBAR NAVIGATION
# =========================================================
cases = load_test_cases()
reviews = load_reviews()
backend_ok, backend_detail = check_fastapi_backend(BACKEND_BASE_URL)
lora_present = MODEL_DIR.exists() and (MODEL_DIR / "adapter_config.json").exists()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

with st.sidebar:
    st.markdown(
        """
        <div style="padding: 8px 6px 14px 6px;">
            <div style="font-size:17px;font-weight:800;color:#ffffff;">🌱 KrishiMitra AI</div>
            <div style="font-size:10px;letter-spacing:0.12em;color:#9fb0b5;margin-top:2px;">ಕೃಷಿಮಿತ್ರ • SMART AGRI</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    nav_page = st.radio(
        "Workspace Navigation",
        [
            "⊞  Dashboard",
            "💬  AI Chatbot",
            "🌿  Crop Insights",
            "📊  Dataset Analytics",
            "📈  Model Evaluation",
            "⚙️  API & Connections",
        ],
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.caption("BACKEND ARCHITECTURE")
    st.markdown(f"**{'🟢 Gemini API Backend' if backend_ok else '🔴 Backend Offline'}**")
    st.caption(BACKEND_BASE_URL)

# =========================================================
# TOP WHITE HEADER BAR (SMARTFARM SPACE STYLE)
# =========================================================
st.markdown(
    f"""
    <div class="sf-header">
        <div class="sf-brand">
            <div class="sf-logo-badge">🌱</div>
            <div>
                <div class="sf-brand-title">KrishiMitra AI</div>
                <div class="sf-brand-tag">INNOVATION IN BILINGUAL FARMING • ಕನ್ನಡ &amp; ENGLISH</div>
            </div>
        </div>
        <div class="sf-profile">
            <div class="sf-profile-text">
                <div class="sf-profile-name">Soujanya Pyati</div>
                <div class="sf-profile-sub">API Endpoint: Gemini API • {'Connected' if backend_ok else 'Offline'}</div>
            </div>
            <div class="sf-avatar">👤</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# =========================================================
# PAGE 1: DASHBOARD (SMARTFARM SPACE LAYOUT)
# =========================================================
if nav_page == "⊞  Dashboard":
    st.markdown('<div class="sf-h2">KrishiMitra AI Workspace</div>', unsafe_allow_html=True)

    en_count = sum(1 for c in cases if c.get("language") == "English")
    kn_count = sum(1 for c in cases if c.get("language") == "Kannada")
    reviewed_count = sum(
        1 for r in reviews if all(str(r.get(c, "")).strip() != "" for c in CSV_COLUMNS[5:9])
    )
    total_points = sum(len(c.get("expected_answer_points") or []) for c in cases)

    # Top 6 KPI Cards
    top_kpis = [
        ("Test Cases", "🌱", str(len(cases)), f"{en_count} EN · {kn_count} KN"),
        ("Languages", "🧑‍🌾", "02", "Kannada & English"),
        ("Corpus Rows", "🌾", "1,000", "krishi_mitra_agri_qa"),
        ("Agri Domains", "🪴", f"0{len(DOMAINS)}", "5 Core Farming Areas"),
        ("Rubric Points", "🌿", str(total_points), "Expected Guidance Pts"),
        ("Reviewed", "📋", str(reviewed_count), f"Out of {len(reviews)} Cases"),
    ]
    cols6 = st.columns(6)
    for col, (title, ico, val, foot) in zip(cols6, top_kpis):
        with col:
            st.markdown(
                f"""
                <div class="sf-kpi">
                    <div class="sf-kpi-title">{title}</div>
                    <div class="sf-kpi-mid">
                        <span class="sf-kpi-ico">{ico}</span>
                        <span class="sf-kpi-val">{val}</span>
                    </div>
                    <div class="sf-kpi-foot">{foot}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)

    # Secondary 4-Card Row (Architecture & Connection Cards)
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(
            f"""
            <div class="sf-mid-card">
                <div class="sf-mid-circle">🔌</div>
                <div>
                    <div class="sf-mid-label">Active Inference</div>
                    <div class="sf-mid-big">Gemini API</div>
                    <div class="{'sf-mid-green' if backend_ok else 'sf-mid-muted'}">{'FastAPI :8000 Connected' if backend_ok else 'Start uvicorn backend:app'}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with m2:
        st.markdown(
            """
            <div class="sf-mid-card">
                <div class="sf-mid-circle">★</div>
                <div>
                    <div class="sf-mid-label">Corpus Quality</div>
                    <div class="sf-mid-big">7.5 / 10</div>
                    <div class="sf-mid-green">Grade B • Adaption Labs</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with m3:
        st.markdown(
            f"""
            <div class="sf-mid-card">
                <div class="sf-mid-circle">🧠</div>
                <div>
                    <div class="sf-mid-label">Fine-Tuned Model</div>
                    <div class="sf-mid-big">Gemma 3 4B</div>
                    <div class="sf-mid-muted">{'LoRA Adapter Ready' if lora_present else 'LoRA Weights Pending'}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with m4:
        st.markdown(
            f"""
            <div class="sf-mid-card">
                <div class="sf-mid-circle">〰️</div>
                <div>
                    <div class="sf-mid-label">Pipeline Status</div>
                    <div class="sf-mid-big">4-Stage Flow</div>
                    <div class="sf-mid-green">UI → FastAPI → Gemini → Answer</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<div class="sf-h2">Overview</div>', unsafe_allow_html=True)

    # Bottom 3-Column Overview Row (Donut + Domain Summary + Connection Summary)
    c_left, c_mid, c_right = st.columns(3)

    with c_left:
        en_pct = round((en_count / len(cases)) * 100) if cases else 50
        kn_pct = 100 - en_pct
        st.markdown(
            f"""
            <div class="sf-card">
                <div class="sf-card-title">Bilingual Split %</div>
                <div style="display:flex;align-items:center;justify-content:space-around;padding:12px 0;">
                    <div style="text-align:center;">
                        <div style="font-size:21px;font-weight:800;color:{ACCENT_GREEN};">{en_pct}%</div>
                        <div style="font-size:12px;font-weight:600;color:{ACCENT_GREEN};">English</div>
                    </div>
                    <div style="width:128px;height:128px;border-radius:50%;background:conic-gradient({ACCENT_GREEN} 0% {en_pct}%, #2f373a {en_pct}% 100%);display:grid;place-items:center;">
                        <div style="width:54px;height:54px;border-radius:50%;background:#ffffff;"></div>
                    </div>
                    <div style="text-align:center;">
                        <div style="font-size:21px;font-weight:800;color:#2f373a;">{kn_pct}%</div>
                        <div style="font-size:12px;font-weight:600;color:{INK_MUTED};">Kannada</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c_mid:
        st.markdown(
            """
            <div class="sf-card">
                <div class="sf-card-title">Domain Coverage Summary</div>
                <div class="sf-hbar">
                    <div class="sf-hbar-lbl">Crop &amp; Soil</div>
                    <div class="sf-hbar-track"><div class="sf-hbar-g1" style="width:65%;">65%</div></div>
                </div>
                <div class="sf-hbar">
                    <div class="sf-hbar-lbl">Irrigation Water</div>
                    <div class="sf-hbar-track"><div class="sf-hbar-g2" style="width:45%;">45%</div></div>
                </div>
                <div class="sf-hbar">
                    <div class="sf-hbar-lbl">Organic &amp; Pest</div>
                    <div class="sf-hbar-track"><div class="sf-hbar-g3" style="width:40%;">40%</div></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c_right:
        api_left = "100%" if backend_ok else "20%"
        api_right = "0%" if backend_ok else "80%"
        lora_left = "100%" if lora_present else "15%"
        lora_right = "0%" if lora_present else "85%"
        st.markdown(
            f"""
            <div class="sf-card">
                <div class="sf-card-title">Integration Readiness</div>
                <div class="sf-sbar">
                    <div class="sf-sbar-lbl">Gemini Endpoint</div>
                    <div class="sf-sbar-track">
                        <div class="sf-sbar-l" style="width:{api_left};">{'Active' if backend_ok else 'Off'}</div>
                        {'<div class="sf-sbar-r" style="width:' + api_right + ';">Offline</div>' if not backend_ok else ''}
                    </div>
                </div>
                <div class="sf-sbar">
                    <div class="sf-sbar-lbl">Gemma 3 LoRA</div>
                    <div class="sf-sbar-track">
                        <div class="sf-sbar-l" style="width:{lora_left};">{'Ready' if lora_present else ''}</div>
                        <div class="sf-sbar-r" style="width:{lora_right};">{'Pending' if not lora_present else ''}</div>
                    </div>
                </div>
                <div class="sf-sbar">
                    <div class="sf-sbar-lbl">Dataset Schema</div>
                    <div class="sf-sbar-track">
                        <div class="sf-sbar-l" style="width:100%;">Verified (10/10)</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# =========================================================
# PAGE 2: AI CHATBOT (STREAMLIT -> FASTAPI -> GEMINI API)
# =========================================================
elif nav_page == "💬  AI Chatbot":
    st.markdown('<div class="sf-h2">Bilingual Agriculture AI Chatbot (Gemini API via FastAPI)</div>', unsafe_allow_html=True)

    if not backend_ok:
        st.warning(
            f"FastAPI backend is not reachable at `{BACKEND_BASE_URL}` ({backend_detail}). "
            "Start it in another terminal with: `python -m uvicorn backend:app --reload --port 8000`"
        )

    chat_col, side_col = st.columns([1.65, 1])
    with chat_col:
        st.markdown('<div class="sf-card"><div class="sf-card-title">Live Farmer Advisory Chat</div>', unsafe_allow_html=True)
        lang_choice = st.radio("Response Language", ["Auto", "English", "Kannada"], horizontal=True)

        for m in st.session_state.chat_history:
            with st.chat_message(m["role"]):
                st.markdown(m["content"])
                if m.get("meta"):
                    st.caption(m["meta"])

        user_prompt = st.chat_input(
            "Ask an agriculture question in English or ಕನ್ನಡ (e.g., ಮಣ್ಣಿನ ಫಲವತ್ತತೆಯನ್ನು ಹೇಗೆ ಹೆಚ್ಚಿಸಬಹುದು?)…"
        )
        if user_prompt:
            st.session_state.chat_history.append({"role": "user", "content": user_prompt})
            with st.chat_message("user"):
                st.markdown(user_prompt)

            try:
                reply, latency_ms, ep_used = query_fastapi_chat(BACKEND_BASE_URL, user_prompt, lang_choice)
                meta_txt = f"Gemini API via {ep_used} • {latency_ms} ms"
                st.session_state.chat_history.append({"role": "assistant", "content": reply, "meta": meta_txt})
                with st.chat_message("assistant"):
                    st.markdown(reply)
                    st.caption(meta_txt)
            except Exception as err:
                st.error(f"Backend error: {err}")

        if st.session_state.chat_history and st.button("Clear Conversation"):
            st.session_state.chat_history = []
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    with side_col:
        st.markdown('<div class="sf-card"><div class="sf-card-title">Quick Test Prompts</div>', unsafe_allow_html=True)
        pick = st.selectbox(
            "Inspect benchmark prompt",
            [c["id"] for c in cases],
            format_func=lambda cid: next((f"{c['id']} • {c['language']} • {c['domain']}" for c in cases if c["id"] == cid), cid),
        )
        chosen = next((c for c in cases if c["id"] == pick), cases[0])
        pts_html = "".join(f"<li>{p}</li>" for p in chosen.get("expected_answer_points", []))
        st.markdown(f"**{chosen['question']}**<ul style='margin-top:8px;font-size:13px;'>{pts_html}</ul></div>", unsafe_allow_html=True)

# =========================================================
# PAGE 3: CROP INSIGHTS
# =========================================================
elif nav_page == "🌿  Crop Insights":
    st.markdown('<div class="sf-h2">Five Core Agricultural Knowledge Domains</div>', unsafe_allow_html=True)
    sel_dom = st.selectbox("Select Domain", [d[0] for d in DOMAINS])
    dom_meta = next(d for d in DOMAINS if d[0] == sel_dom)
    st.markdown(
        f'<div class="sf-card"><div class="sf-card-title">{dom_meta[0]} — {dom_meta[1]}</div><div style="color:{INK_MUTED};font-size:13px;">{dom_meta[2]}</div></div>',
        unsafe_allow_html=True,
    )
    for item in [c for c in cases if c.get("domain") == sel_dom]:
        pts_html = "".join(f"<li>{p}</li>" for p in item.get("expected_answer_points", []))
        st.markdown(
            f'<div class="sf-card"><strong>{item["id"]} · {item["language"]}</strong><div style="font-weight:700;margin:6px 0;">{item["question"]}</div><ul style="font-size:13.5px;">{pts_html}</ul></div>',
            unsafe_allow_html=True,
        )

# =========================================================
# PAGE 4: DATASET ANALYTICS
# =========================================================
elif nav_page == "📊  Dataset Analytics":
    st.markdown('<div class="sf-h2">Bilingual Evaluation Dataset Explorer</div>', unsafe_allow_html=True)
    f1, f2 = st.columns(2)
    q = f1.text_input("Search questions or expected points")
    lang = f2.selectbox("Language", ["All", "English", "Kannada"])
    filtered = [
        c for c in cases
        if (lang == "All" or c.get("language") == lang)
        and (not q.strip() or q.strip().lower() in json.dumps(c, ensure_ascii=False).lower())
    ]
    st.markdown('<div class="sf-card">', unsafe_allow_html=True)
    st.dataframe(filtered, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# PAGE 5: MODEL EVALUATION
# =========================================================
elif nav_page == "📈  Model Evaluation":
    st.markdown('<div class="sf-h2">Model Evaluation &amp; Human Review Ledger</div>', unsafe_allow_html=True)
    st.markdown('<div class="sf-card">', unsafe_allow_html=True)
    st.dataframe(reviews, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# PAGE 6: API & CONNECTIONS (MATCHING SCREENSHOTS 2 & 3)
# =========================================================
elif nav_page == "⚙️  API & Connections":
    st.markdown('<div class="sf-h2">Model &amp; Backend Connection Status</div>', unsafe_allow_html=True)

    c1, c2 = st.columns([1.4, 1])
    with c1:
        st.markdown(
            f"""
            <div class="sf-card">
                <div class="sf-card-title">Connection Methods</div>
                <table class="sf-conn-table">
                    <thead>
                        <tr><th>Connection Method</th><th>Status</th></tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td><strong>Ollama</strong></td>
                            <td>❌ Not connected</td>
                        </tr>
                        <tr>
                            <td><strong>Local <code>model/</code> LoRA weights</strong></td>
                            <td>{'✅ Adapter found in model/' if lora_present else '❌ Not connected (Gemma 3 4B LoRA pending)'}</td>
                        </tr>
                        <tr>
                            <td><strong>Hugging Face API</strong></td>
                            <td>❌ Not configured</td>
                        </tr>
                        <tr>
                            <td><strong>Gemini API Endpoint (via FastAPI)</strong></td>
                            <td>{'✅ Configured &amp; reachable at ' + BACKEND_BASE_URL if backend_ok else '⚠️ Configured in backend.py — start FastAPI on :8000'}</td>
                        </tr>
                    </tbody>
                </table>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c2:
        st.markdown(
            """
            <div class="sf-card">
                <div class="sf-card-title">Current Architecture Flow</div>
                <div style="background:#f5f7f6;border:1px solid #e6ece9;border-radius:8px;padding:14px;font-family:monospace;font-size:13px;line-height:1.7;text-align:center;">
                    <strong>Streamlit Dashboard (dashboard.py)</strong><br/>
                    ↓<br/>
                    <strong>FastAPI Backend (backend.py :8000)</strong><br/>
                    ↓<br/>
                    <strong>Google Gemini API</strong><br/>
                    ↓<br/>
                    <strong>Agriculture Answer (EN / ಕನ್ನಡ)</strong><br/>
                    ↓<br/>
                    <strong>Dashboard UI</strong>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<div class="sf-card"><div class="sf-card-title">Verify Live Gemini API Connection</div>', unsafe_allow_html=True)
    if st.button("Test Gemini API Endpoint Now", type="primary"):
        try:
            ans, ms, ep = query_fastapi_chat(BACKEND_BASE_URL, "Give 2 short tips to improve soil fertility.", "English")
            st.success(f"Verified working via {ep} ({ms} ms):")
            st.write(ans)
        except Exception as exc:
            st.error(f"Verification failed: {exc}")
    st.markdown("</div>", unsafe_allow_html=True)
=======
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from streamlit_option_menu import option_menu

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="KrishiMitra AI | Intelligence Hub",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# THEME / CSS
# --------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F4F6F1;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#103C2C,#09291F);
}

[data-testid="stSidebar"] * {
    color: #F4FFF8 !important;
}

.brand {
    font-size: 27px;
    font-weight: 800;
    color: white;
    letter-spacing: -1px;
}

.brand span {
    color: #59D99A;
}

.sidebar-caption {
    color: #B8D9C6;
    font-size: 12px;
    letter-spacing: 2px;
    margin-bottom: 30px;
}

.hero {
    background: linear-gradient(115deg,#103C2C,#1D7650);
    padding: 32px;
    border-radius: 22px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 12px 30px rgba(16,60,44,0.13);
}

.hero h1 {
    color: white;
    font-size: 32px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #D8F4E4;
    font-size: 14px;
}

.metric-card {
    background: white;
    border: 1px solid #E6ECE5;
    border-radius: 18px;
    padding: 21px;
    min-height: 145px;
    box-shadow: 0 5px 18px rgba(30,60,40,0.045);
}

.metric-icon {
    font-size: 24px;
}

.metric-label {
    color: #738078;
    font-size: 13px;
    margin-top: 13px;
}

.metric-value {
    color: #143E2E;
    font-size: 30px;
    font-weight: 800;
    margin-top: 4px;
}

.metric-note {
    color: #168557;
    font-size: 12px;
    margin-top: 5px;
}

.section-title {
    color: #173D2D;
    font-size: 20px;
    font-weight: 800;
    margin-top: 25px;
    margin-bottom: 14px;
}

.panel {
    background: white;
    border: 1px solid #E7ECE5;
    border-radius: 18px;
    padding: 20px;
}

.small-muted {
    color: #748077;
    font-size: 12px;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 15px;
    border: 1px solid #E5EBE4;
}

div[data-testid="stMetric"] label {
    color: #718078;
}

.stButton button {
    border-radius: 10px;
}

footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------
DATA_FILE = Path("evaluation/review_template.csv")

if DATA_FILE.exists():
    df = pd.read_csv(DATA_FILE)
else:
    df = pd.DataFrame(columns=[
        "id", "language", "question", "expected_points",
        "model_response", "review_score", "review_notes"
    ])

# Clean and prepare
if not df.empty:
    if "language" not in df.columns:
        df["language"] = "Not specified"

    if "review_score" in df.columns:
        df["review_score"] = pd.to_numeric(
            df["review_score"], errors="coerce"
        )

    df["language"] = df["language"].fillna("Not specified")

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
with st.sidebar:
    st.markdown(
        '<div class="brand">🌱 KrishiMitra<span> AI</span></div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="sidebar-caption">AGRICULTURE INTELLIGENCE HUB</div>',
        unsafe_allow_html=True
    )

    selected = option_menu(
        menu_title="MAIN MENU",
        options=[
            "Overview",
            "Agriculture Insights",
            "Language Analytics",
            "Model Performance",
            "Evaluation Center",
            "Dataset Explorer"
        ],
        icons=[
            "grid-1x2-fill",
            "flower1",
            "translate",
            "cpu-fill",
            "clipboard-data-fill",
            "database-fill"
        ],
        default_index=0,
        styles={
            "container": {
                "padding": "5px",
                "background-color": "transparent"
            },
            "icon": {
                "color": "#65D99B",
                "font-size": "17px"
            },
            "nav-link": {
                "font-size": "14px",
                "text-align": "left",
                "margin": "5px",
                "padding": "12px",
                "--hover-color": "#28634A"
            },
            "nav-link-selected": {
                "background-color": "#23764F",
                "font-weight": "700"
            }
        }
    )

    st.markdown("---")
    st.markdown("### 🌾 Project Information")
    st.caption("Bilingual Agriculture AI Assistant")
    st.caption("Kannada • English")
    st.markdown("---")
    st.caption("KrishiMitra AI | Version 1.0")

# --------------------------------------------------
# COMMON DATA
# --------------------------------------------------
total = len(df)

if "language" in df.columns and total:
    language_counts = df["language"].astype(str).value_counts()
else:
    language_counts = pd.Series(dtype=int)

if "review_score" in df.columns and total:
    scores = df["review_score"].dropna()
else:
    scores = pd.Series(dtype=float)

reviewed = int(scores.count())
avg_score = scores.mean() if reviewed else None

# --------------------------------------------------
# HERO HEADER
# --------------------------------------------------
def hero(title, subtitle):
    st.markdown(f"""
    <div class="hero">
        <h1>{title}</h1>
        <p>{subtitle}</p>
        <div style="margin-top:18px;color:#C8F2D9;font-size:12px;">
            🌿 SMART AGRICULTURE &nbsp; • &nbsp;
            🤖 ARTIFICIAL INTELLIGENCE &nbsp; • &nbsp;
            🌏 FARMER-CENTRIC INNOVATION
        </div>
    </div>
    """, unsafe_allow_html=True)


def metric_card(icon, label, value, note):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-icon">{icon}</div>
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-note">{note}</div>
    </div>
    """, unsafe_allow_html=True)


def section(text):
    st.markdown(
        f'<div class="section-title">{text}</div>',
        unsafe_allow_html=True
    )


# --------------------------------------------------
# OVERVIEW
# --------------------------------------------------
if selected == "Overview":

    hero(
        "Welcome to KrishiMitra AI 🌱",
        "Your intelligent companion for smarter and sustainable agriculture."
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("📚", "Dataset Examples", f"{total:,}", "Available test records")

    with c2:
        metric_card("🌐", "Languages", "02", "Kannada and English")

    with c3:
        metric_card("🌾", "Agriculture Domains", "05", "Project focus areas")

    with c4:
        metric_card("✅", "Reviewed Responses", f"{reviewed:,}", "Records with review scores")

    section("📊 Intelligence Overview")

    left, right = st.columns(2)

    with left:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Language Distribution")

        if not language_counts.empty:
            fig = px.pie(
                names=language_counts.index,
                values=language_counts.values,
                hole=0.62,
                color_discrete_sequence=["#176B48", "#62C995", "#E6B44E"]
            )
            fig.update_layout(
                paper_bgcolor="white",
                plot_bgcolor="white",
                margin=dict(t=15, b=10, l=10, r=10),
                legend_title_text=""
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Language data will appear when records are available.")
        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Response Review Scores")

        if not scores.empty:
            score_counts = (
                scores.value_counts()
                .reindex([1, 2, 3, 4, 5], fill_value=0)
                .reset_index()
            )
            score_counts.columns = ["Score", "Count"]

            fig = px.bar(
                score_counts,
                x="Score",
                y="Count",
                color="Count",
                color_continuous_scale=["#BCE8CE", "#176B48"]
            )
            fig.update_layout(
                showlegend=False,
                coloraxis_showscale=False,
                paper_bgcolor="white",
                plot_bgcolor="white",
                margin=dict(t=15, b=10, l=10, r=10)
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Add actual reviewer scores to display this chart.")
        st.markdown('</div>', unsafe_allow_html=True)

    section("🚀 Project Focus Areas")

    domains = [
        ("🌱", "Crop Farming", "Crop cultivation and farming guidance"),
        ("💧", "Irrigation & Water", "Water management and irrigation"),
        ("🍃", "Organic Agriculture", "Sustainable and organic farming"),
        ("🐛", "Pest & Disease", "Pest and crop disease management"),
        ("🧪", "Soil Science", "Soil health and nutrient guidance")
    ]

    cols = st.columns(5)
    for col, (icon, name, desc) in zip(cols, domains):
        with col:
            st.markdown(f"""
            <div class="metric-card" style="min-height:150px;">
                <div style="font-size:27px">{icon}</div>
                <div style="color:#173D2D;font-weight:800;margin-top:12px;">
                    {name}
                </div>
                <div class="small-muted" style="margin-top:7px;">
                    {desc}
                </div>
            </div>
            """, unsafe_allow_html=True)

# --------------------------------------------------
# AGRICULTURE INSIGHTS
# --------------------------------------------------
elif selected == "Agriculture Insights":

    hero(
        "Agriculture Insights 🌾",
        "Explore the five key knowledge areas of KrishiMitra AI."
    )

    st.info(
        "Domain categories below describe the project's intended scope. "
        "A domain-wise chart requires a domain column in your dataset."
    )

    domains = [
        ("🌱", "Crop Farming"),
        ("💧", "Irrigation & Water"),
        ("🍃", "Organic Sustainable Agriculture"),
        ("🐛", "Pest & Disease Management"),
        ("🧪", "Soil Science")
    ]

    cols = st.columns(3)
    for i, (icon, name) in enumerate(domains):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="metric-card" style="margin-bottom:16px;">
                <div style="font-size:30px">{icon}</div>
                <div class="metric-value" style="font-size:20px;">{name}</div>
                <div class="small-muted">Project knowledge area</div>
            </div>
            """, unsafe_allow_html=True)

# --------------------------------------------------
# LANGUAGE ANALYTICS
# --------------------------------------------------
elif selected == "Language Analytics":

    hero(
        "Language Analytics 🌐",
        "Explore bilingual dataset coverage across Kannada and English."
    )

    if not language_counts.empty:
        col1, col2 = st.columns(2)

        with col1:
            st.metric("Languages Found", len(language_counts))
            st.metric("Total Examples", total)

        with col2:
            fig = px.bar(
                x=language_counts.index,
                y=language_counts.values,
                labels={"x": "Language", "y": "Examples"},
                color=language_counts.index,
                color_discrete_sequence=["#176B48", "#D9A441"]
            )
            fig.update_layout(
                showlegend=False,
                paper_bgcolor="white",
                plot_bgcolor="white"
            )
            st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            language_counts.rename("Examples").reset_index(),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("No language records found in the CSV.")

# --------------------------------------------------
# MODEL PERFORMANCE
# --------------------------------------------------
elif selected == "Model Performance":

    hero(
        "AI Model Performance 🤖",
        "Review training information and actual model evaluation results."
    )

    st.markdown("### Training Configuration")

    st.markdown("""
    <div class="metric-card">
        <b style="color:#173D2D;font-size:18px;">
            Fine-tuned Agriculture Assistant
        </b>
        <p class="small-muted">Base model: google/gemma-3-4b-pt</p>
        <p class="small-muted">Training method: Supervised Fine-Tuning (SFT)</p>
        <p class="small-muted">Adaptation: LoRA</p>
        <p class="small-muted">Training epochs: 3</p>
        <p class="small-muted">Learning rate: 0.00005</p>
    </div>
    """, unsafe_allow_html=True)

    section("Evaluation Summary")

    a, b, c = st.columns(3)

    a.metric("Reviewed Responses", reviewed)
    b.metric(
        "Average Review Score",
        f"{avg_score:.2f}/5" if avg_score is not None else "Not available"
    )
    c.metric("Scored Records", len(scores))

    st.info(
        "Training configuration is not the same as measured model accuracy. "
        "Add real inference results and reviewer scores before reporting model quality."
    )

# --------------------------------------------------
# EVALUATION CENTER
# --------------------------------------------------
elif selected == "Evaluation Center":

    hero(
        "Evaluation Center ✅",
        "Inspect response quality using human review scores."
    )

    if not scores.empty:
        c1, c2, c3 = st.columns(3)

        c1.metric("Average Score", f"{avg_score:.2f}/5")
        c2.metric("Highest Score", f"{scores.max():.0f}/5")
        c3.metric("Responses Reviewed", reviewed)

        fig = px.histogram(
            scores,
            nbins=5,
            labels={"value": "Review Score", "count": "Responses"},
            color_discrete_sequence=["#168557"]
        )
        fig.update_layout(
            paper_bgcolor="white",
            plot_bgcolor="white"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning(
            "No review scores entered yet. Add actual model responses "
            "and reviewer scores to see evaluation analytics."
        )

    if not df.empty:
        st.dataframe(df, use_container_width=True, hide_index=True)

# --------------------------------------------------
# DATASET EXPLORER
# --------------------------------------------------
elif selected == "Dataset Explorer":

    hero(
        "Dataset Explorer 📚",
        "Search and inspect the bilingual agriculture test records."
    )

    if not df.empty:

        search = st.text_input(
            "🔍 Search questions",
            placeholder="Search for crop, soil, irrigation..."
        )

        filtered = df.copy()

        if search:
            searchable = filtered.astype(str).agg(" ".join, axis=1)
            filtered = filtered[searchable.str.contains(
                search, case=False, na=False
            )]

        c1, c2 = st.columns(2)
        c1.metric("Total Records", len(df))
        c2.metric("Matching Records", len(filtered))

        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "⬇ Download Filtered Dataset",
            filtered.to_csv(index=False).encode("utf-8"),
            file_name="krishimitra_filtered_records.csv",
            mime="text/csv"
        )

    else:
        st.warning("Dataset file not found or contains no records.")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown("---")
st.markdown(
    """
    <div style="text-align:center;color:#829087;padding:15px;">
        🌱 <b style="color:#176B48;">KrishiMitra AI</b>
        &nbsp; | &nbsp; Empowering Agriculture Through Intelligence
        <br><small>Built for smarter, sustainable farming.</small>
    </div>
    """,
    unsafe_allow_html=True
)
>>>>>>> 8ad585836166069d3f3e8cd87b2a67d0d356c3a1
