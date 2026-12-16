# KrishiMitra AI
## Intelligent Bilingual Agriculture Assistant for Farmers

### 1. Project Overview

KrishiMitra AI is an AI-powered bilingual agriculture assistant designed to make agricultural knowledge more accessible to farmers through Kannada and English.

The platform provides a conversational interface where users can ask agriculture-related questions and receive AI-generated guidance.

The project focuses on improving access to agricultural information through artificial intelligence and regional-language interaction.

### 2. Problem Statement

Farmers often face challenges accessing understandable agricultural information because of language barriers, limited digital resources, and difficulty finding relevant farming guidance.

This can make it harder to obtain information about crop management, irrigation, soil fertility, organic agriculture, and pest control.

### 3. Proposed Solution

KrishiMitra AI provides a bilingual conversational assistant that allows farmers to ask agriculture-related questions in Kannada or English.

It combines an interactive dashboard, a Python backend, and AI-powered response generation.

### 4. Main Features

- Bilingual interaction in Kannada and English.
- Agriculture-focused AI chatbot.
- Crop farming information.
- Irrigation and water management.
- Organic and sustainable agriculture.
- Pest and disease management information.
- Soil science and fertility guidance.
- Interactive project dashboard.

### 5. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Dashboard | Streamlit |
| Backend API | FastAPI |
| Current AI Inference | Google Gemini API |
| Base Model Experiment | Google Gemma 3 4B |
| Fine-tuning Approach | LoRA |
| Model Hosting | Hugging Face |
| Data Processing | Pandas |
| API Communication | HTTP / JSON |

### 6. AI Model Approach

The project includes experimentation with Google Gemma 3 4B and Low-Rank Adaptation (LoRA) for agriculture-focused fine-tuning.

The currently tested chatbot inference uses the Google Gemini API.

These are separate model approaches. The fine-tuned Gemma adapter is not currently confirmed as the active chatbot inference model.

### 7. System Architecture

Farmer / User  
↓  
KrishiMitra AI Dashboard  
↓  
Language Selection  
↓  
FastAPI Backend  
↓  
Google Gemini API  
↓  
Agriculture-focused Response  
↓  
Answer displayed on Dashboard

### 8. Five Agricultural Domains

1. Crop Farming
2. Irrigation and Water Management
3. Organic and Sustainable Agriculture
4. Pest and Disease Management
5. Soil Science

### 9. Project Setup

Install Python and the project dependencies.

Clone the repository:

```bash
git clone https://github.com/soujanyapyati/krishimitra-ai.git
cd krishimitra-ai
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the Gemini API key using a local `.env` file. Never upload API keys to GitHub.

Start the backend:

```bash
python -m uvicorn backend:app --reload --port 8000
```

Start the dashboard in another terminal:

```bash
python -m streamlit run dashboard.py
```

### 10. Social Impact

KrishiMitra AI aims to:

- Improve access to agricultural knowledge.
- Reduce language barriers.
- Support sustainable farming awareness.
- Encourage the use of AI for agricultural challenges.
- Make digital agricultural assistance more accessible.

### 11. Limitations

- AI-generated agricultural information should be verified before practical application.
- Responses depend on the availability of the configured AI service.
- Agricultural recommendations may vary according to location, crop, and soil conditions.
- The fine-tuned Gemma adapter is not yet confirmed as the active inference model.

### 12. Future Enhancements

- Voice-based Kannada agricultural assistance.
- Crop disease detection using images.
- Weather-based crop recommendations.
- Regional agricultural recommendations.
- Integration with verified agricultural information sources.
- Mobile application support.

### 13. Conclusion

KrishiMitra AI demonstrates how artificial intelligence and regional-language technology can help make agricultural information more accessible.

The project aims to support farmers through an easy-to-use bilingual digital assistant.

**KrishiMitra AI — Empowering Farmers Through Artificial Intelligence.**
