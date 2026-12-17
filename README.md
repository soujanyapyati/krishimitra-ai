# 🌱 KrishiMitra AI – Intelligent Bilingual Agriculture Assistant

### AI-Powered Agriculture Intelligence Platform | Kannada & English

**Developed for: HackCulture – Adaptive Intelligence Challenge (Elimination Round)**

KrishiMitra AI is an AI-powered bilingual agriculture assistant designed to make agricultural knowledge more accessible to farmers through Kannada and English language support.

The platform combines Artificial Intelligence, a user-friendly dashboard, and agriculture-focused question answering to explore how technology can support the farming community.

---

## 🌾 1. Problem Statement

Agriculture plays an important role in society and the economy. However, accessing useful agricultural information can be challenging, especially when information is not available in farmers' preferred regional languages.

Farmers may need guidance about crop farming, irrigation, pest management, soil health, and sustainable agricultural practices.

KrishiMitra AI explores how Artificial Intelligence and regional-language support can help address this challenge.

## 💡 2. Proposed Solution

KrishiMitra AI provides a bilingual AI agriculture assistant that supports users in Kannada and English.

Users can interact with the chatbot and explore agriculture-related information through an interactive dashboard.

The platform focuses on five major agricultural domains:

- 🌾 Crop Farming
- 💧 Irrigation and Water Management
- 🌿 Organic and Sustainable Agriculture
- 🐛 Pest and Disease Management
- 🌱 Soil Science

## 🚀 3. Key Features

- **Bilingual AI Chatbot:** Agriculture-related question answering in Kannada and English.
- **Interactive Dashboard:** User-friendly interface for accessing agricultural information.
- **Crop Insights:** Agriculture information organized around important farming topics.
- **Dataset Analytics:** Explore bilingual agriculture question-and-answer data.
- **Model Evaluation:** Interface for reviewing and assessing model responses.
- **API Integration:** FastAPI backend connected to the chatbot service.

## 🖥️ 4. Dashboard Modules

| Module | Description |
|---|---|
| Overview | Main project dashboard |
| AI Chatbot | Kannada and English agriculture assistant |
| Crop Insights | Agriculture-related information |
| Dataset Analytics | Bilingual dataset exploration |
| Model Evaluation | Response evaluation and review |
| API & Connections | Backend and service connection information |

## 🧠 5. AI Approach and Architecture

The current working application uses Google Gemini API to generate agriculture-related responses.

### Current Architecture

Farmer / User  
↓  
Streamlit Dashboard  
↓  
FastAPI Backend  
↓  
Google Gemini API  
↓  
Agriculture-related Response  
↓  
User

### Experimental Model Development

The project also includes an experimental Gemma 3 4B LoRA adapter developed using a bilingual agriculture question-and-answer dataset.

The adapter is separately hosted on Hugging Face for further experimentation.

**Important Model Status:**
- Google Gemini API: Used by the current working chatbot.
- Gemma 3 4B LoRA Adapter: Experimental and not currently connected to the live chatbot.

## 🛠️ 6. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive dashboard |
| FastAPI | Backend API |
| Google Gemini API | Current chatbot response generation |
| Gemma 3 4B | Experimental base model |
| LoRA | Experimental model adaptation |
| Hugging Face | Model hosting |
| Kaggle | Dataset and notebook hosting |
| GitHub | Source code management |

## 📊 7. Dataset

The project uses a bilingual agriculture question-and-answer dataset covering agricultural topics in Kannada and English.

The dataset supports agriculture-focused AI experimentation and model adaptation.

**Kaggle Dataset:**

https://www.kaggle.com/datasets/soujanyanagarajpyati/krishimitra-ai-bilingual-agriculture-dataset

## 🤖 8. Hugging Face Model

The experimental Gemma 3 4B LoRA adapter is available on Hugging Face.

**Model Repository:**

https://huggingface.co/Soujanyanp/KrishiMitra-AI

**Model Details:**
- Base Model: Google Gemma 3 4B
- Adaptation Method: LoRA
- Languages: Kannada and English
- Domain: Agriculture

The adapter is experimental and is not currently used by the live chatbot.

## 📓 9. Kaggle Notebook

The Kaggle notebook documents the inspection and experimentation associated with the Gemma 3 LoRA adapter.

**Notebook:**

https://www.kaggle.com/code/soujanyanagarajpyati/notebook1f4ce7a150

## ⚙️ 10. Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/soujanyapyati/krishi-mitra-ai.git
```

### Step 2: Open the Project Folder

```bash
cd krishi-mitra-ai
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

If a `requirements.txt` file is available:

```bash
pip install -r requirements.txt
```

Otherwise, install the core packages:

```bash
pip install streamlit fastapi uvicorn python-dotenv google-genai requests pandas
```

### Step 5: Configure the API Key

Create a `.env` file in the project root directory.

Add your Google Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own API key. Never upload your API key or `.env` file to GitHub.

### Step 6: Start the Backend

```bash
python -m uvicorn backend:app --reload --port 8000
```

### Step 7: Start the Dashboard

Open another terminal in the project folder and run:

```bash
python -m streamlit run dashboard.py
```

The dashboard will open in your browser.

## 🎯 11. Project Goals

- Improve access to agriculture-related information.
- Support regional-language interaction.
- Explore AI applications in agriculture.
- Develop an accessible bilingual agriculture assistant.
- Encourage technology-driven agricultural innovation.

## 🔮 12. Future Enhancements

- Connect and deploy the experimental Gemma 3 LoRA adapter.
- Improve Kannada agriculture question answering.
- Add crop disease image recognition.
- Integrate weather and crop recommendation services.
- Improve response evaluation and accuracy.
- Explore voice-based interaction for farmers.

## 🏆 13. Challenge Information

**Challenge:** HackCulture – Adaptive Intelligence Challenge  
**Round:** Elimination Round  
**Project:** KrishiMitra AI – Intelligent Bilingual Agriculture Assistant

This project explores the potential of Artificial Intelligence to address real-world agricultural information accessibility challenges.

## 👩‍💻 14. Developer

**Soujanya Nagaraj Pyati**

AIML Student | AI Enthusiast | Building Solutions for Society

## 🔗 15. Project Links

- **GitHub:** https://github.com/soujanyapyati/krishi-mitra-ai
- **Kaggle Notebook:** https://www.kaggle.com/code/soujanyanagarajpyati/notebook1f4ce7a150
- **Kaggle Dataset:** https://www.kaggle.com/datasets/soujanyanagarajpyati/krishimitra-ai-bilingual-agriculture-dataset
- **Hugging Face Model:** https://huggingface.co/Soujanyanp/KrishiMitra-AI
- **X Project Post:** https://x.com/Soujanyanp/status/2133519165134918033

---

### 🌱 AI for Agriculture. Innovation for Society.

**KrishiMitra AI – Making Agricultural Knowledge More Accessible Through Artificial Intelligence.**
