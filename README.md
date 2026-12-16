# 🌱 KrishiMitra AI
### Intelligent Bilingual Agriculture Assistant for Farmers

**An AI-powered agriculture assistant designed to help farmers access agricultural knowledge in Kannada and English.**

---

## 📌 Project Overview

KrishiMitra AI is a bilingual AI-based agriculture assistant that helps farmers understand farming practices, crop management, irrigation, soil health, organic farming, and pest and disease management.

The project aims to make agricultural information more accessible through an AI-powered conversational interface supporting Kannada and English.

## 🎯 Problem Statement

Farmers often face difficulties accessing reliable agricultural information because of language barriers, limited digital resources, and a lack of easily understandable technical guidance.

Important information about crop management, irrigation, soil health, and pest control may not always be accessible in their preferred language.

## 💡 Our Solution

KrishiMitra AI provides a conversational agriculture assistant that helps users ask farming-related questions and receive understandable responses.

The platform focuses on:
- Kannada and English language support.
- Agriculture-focused question answering.
- Easy-to-use chatbot interface.
- Organized agricultural knowledge across five domains.
- AI-based assistance for farming-related queries.

## ✨ Key Features

- 🌾 **Crop Farming:** Crop cultivation and farming practices.
- 💧 **Irrigation & Water Management:** Water usage and irrigation guidance.
- 🌿 **Organic Agriculture:** Sustainable and organic farming information.
- 🐛 **Pest & Disease Management:** Information about common crop pests and diseases.
- 🧪 **Soil Science:** Soil health, fertility, and soil management.
- 💬 **Bilingual Chatbot:** Kannada and English interaction.
- 📊 **Dashboard:** Agriculture information and project insights.
- 🤖 **AI Integration:** Designed around a Gemma 3 model with LoRA fine-tuning.

## 🧠 AI Approach and Architecture

The project uses a domain-focused agriculture question-answering approach.

### Model Information

| Component | Details |
|---|---|
| Base Model | Google Gemma 3 4B |
| Fine-tuning | Supervised Fine-Tuning (SFT) |
| Adaptation | LoRA |
| LoRA Rank | 32 |
| LoRA Alpha | 64 |
| Training Epochs | 3 |
| Dataset | Agriculture Question-Answer Dataset |
| Dataset Size | 1,000 initial records |
| Languages | Kannada and English |

### System Architecture

```text
       Farmer / User
             |
             v
      KrishiMitra AI
         Dashboard
             |
             v
      Language Selection
       Kannada / English
             |
             v
       Python Backend
             |
             v
      AI Model Layer
     Gemma 3 + LoRA
             |
             v
   Agriculture Knowledge
       Question Answering
             |
             v
     Response to User
```

*Note: The architecture represents the intended model integration. Actual inference availability depends on the configured model backend.*

## 🛠️ Technologies Used

- Python
- Streamlit
- FastAPI
- Google Gemma 3
- Hugging Face
- LoRA Fine-tuning
- Transformers
- PEFT
- Pandas
- HTML and CSS

## 📂 Project Structure

```text
krishimitra-ai/
│
├── assets/
├── data/
├── docs/
├── evaluation/
├── examples/
├── model/
├── src/
├── web/
│
├── app.py
├── dashboard.py
├── dashboard.png
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## 📸 Dashboard Preview

![KrishiMitra AI Dashboard](dashboard.png)

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/soujanyapyati/krishimitra-ai.git
```

### 2. Open the Project Folder

```bash
cd krishimitra-ai
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Dashboard

```bash
python -m streamlit run dashboard.py
```

Open the local URL displayed in your terminal.

### 7. Run the Backend (if configured)

Open a second terminal:

```bash
python -m uvicorn backend:app --reload --port 8000
```

Backend API documentation:

```text
http://127.0.0.1:8000/docs
```

## 🤗 Hugging Face Model

The project's fine-tuned model adapter is available here:

[KrishiMitra AI – Hugging Face](https://huggingface.co/Soujanyanp/KrishiMitra-AI)

## 🌍 Social Impact

KrishiMitra AI aims to:

- Reduce language barriers in agricultural information access.
- Support farmers with understandable farming guidance.
- Encourage sustainable agricultural practices.
- Improve access to digital agricultural knowledge.
- Promote the use of AI for real-world societal challenges.

## 🔮 Future Enhancements

- Voice-based
