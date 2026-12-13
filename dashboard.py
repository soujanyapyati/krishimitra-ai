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