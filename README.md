🌱 KrishiMitra AI

Bilingual AI-Powered Agricultural Assistant for Smarter Farming

KrishiMitra AI is an AI-powered agricultural assistant designed to help farmers access useful farming information in Kannada and English. It focuses on providing accessible agricultural guidance across crop farming, irrigation, soil science, pest and disease management, and sustainable agriculture.

---

🌍 Problem Statement

Farmers often face difficulties accessing reliable agricultural information in their preferred language. Language barriers, limited access to digital resources, and challenges in understanding farming practices can affect agricultural decision-making.

KrishiMitra AI aims to make agricultural knowledge more accessible through a bilingual AI-based approach.

💡 Our Solution

KrishiMitra AI is designed to:

- Support agricultural questions in Kannada and English.
- Provide farming-related information across multiple agricultural domains.
- Use a customized AI model trained through supervised fine-tuning.
- Support accessible agricultural knowledge for farming communities.
- Provide a dashboard for exploring dataset and evaluation information.

🎯 Project Objectives

1. Improve access to agricultural knowledge.
2. Support Kannada and English agricultural queries.
3. Explore domain-specific AI model customization.
4. Organize agricultural knowledge across five focus areas.
5. Build a dashboard to monitor project data and evaluation progress.

🧠 AI Approach

The project uses a customized model development workflow.

Component| Technology / Approach
Base model| Gemma 3 4B
Model training| Supervised Fine-Tuning (SFT)
Fine-tuning method| LoRA
Training optimization| Adaption AutoScientist
Dataset| Synthetic bilingual agricultural Q&A
Languages| Kannada and English
Dashboard| Streamlit
Data visualization| Plotly
Programming language| Python

🏗️ System Architecture

The following diagram represents the implemented project workflow, from dataset preparation to dashboard analytics.

flowchart TD
    A["Agricultural Knowledge Dataset<br/>Kannada + English"] --> B["Adaption Labs<br/>Dataset Creation and Expansion"]
    B --> C["Dataset Validation<br/>Python Validation Script"]
    C --> D["Gemma 3 4B<br/>Base Model"]
    D --> E["AutoScientist<br/>Training Optimization"]
    E --> F["Supervised Fine-Tuning<br/>LoRA Adaptation"]
    F --> G["KrishiMitra AI<br/>Trained Model"]
    C --> H["Evaluation Preparation<br/>Test Cases and Review Template"]
    G --> H
    H --> I["Streamlit Dashboard"]
    C --> I
    I --> J["Dataset Analytics"]
    I --> K["Language Analytics"]
    I --> L["Evaluation Review"]

Architecture note: The dashboard currently displays dataset and evaluation information. Live inference from the trained model is a planned integration unless separately connected and verified.

🌾 Agricultural Focus Areas

KrishiMitra AI focuses on five agricultural domains:

1. Crop Farming – Crop-related knowledge and farming practices.
2. Irrigation and Water Management – Water usage and irrigation guidance.
3. Organic and Sustainable Agriculture – Environment-friendly farming practices.
4. Pest and Disease Management – Agricultural pest and plant disease information.
5. Soil Science – Soil health, nutrients, and soil management.

📚 Dataset Development

A synthetic bilingual agricultural question-and-answer dataset was created for the project.

Dataset details:

- Dataset name: "krishi_mitra_agri_qa"
- Initial dataset size: 1,000 records
- Languages: Kannada and English
- Domain: Agriculture
- Focus areas: Five agricultural domains
- Format: Instruction-based training data

The dataset was designed for domain-specific model customization. Synthetic data is not a substitute for verified agricultural recommendations from experts.

⚙️ Model Training Methodology

The project uses the following training workflow:

1. Prepare the agricultural instruction dataset.
2. Validate the dataset using Python.
3. Select Gemma 3 4B as the base model.
4. Use Adaption AutoScientist to optimize the training configuration.
5. Apply Supervised Fine-Tuning (SFT).
6. Use Low-Rank Adaptation (LoRA) for parameter-efficient fine-tuning.
7. Prepare evaluation test cases and human-review templates.

Training configuration:

Parameter| Value
Base model| Gemma 3 4B
Training method| SFT
Fine-tuning| LoRA
LoRA rank| 32
LoRA alpha| 64
Epochs| 3
Learning rate| 0.00005
Batch size| Maximum supported

📊 Evaluation Strategy

Evaluation preparation includes:

- Dataset validation.
- Bilingual test cases.
- Review templates for model responses.
- Human review using a 1–5 scoring scale.
- Review notes for answer quality and relevance.

Actual model accuracy and performance results will be reported only after completing inference-based testing and review.

🖥️ Dashboard

The Streamlit dashboard is designed to present project information through:

- Overview
- Agriculture Insights
- Language Analytics
- Model Performance Configuration
- Evaluation Center
- Dataset Explorer

The dashboard uses Python, Streamlit, Pandas, and Plotly.

🛠️ Technologies Used

- Python
- Adaption Labs
- Gemma 3 4B
- AutoScientist
- Supervised Fine-Tuning
- LoRA
- Streamlit
- Plotly
- Pandas
- Git and GitHub

📁 Project Structure

krishi-mitra-ai/
│
├── README.md
├── requirements.txt
├── dashboard.py
│
├── assets/
│   └── Architecture.png
│
├── data/
│   ├── README.md
│   └── dataset_schema.json
│
├── docs/
│   ├── architecture.md
│   ├── methodology.md
│   └── evaluation.md
│
├── src/
│   ├── validate_dataset.py
│   └── evaluate.py
│
├── evaluation/
│   ├── test_cases.json
│   ├── results.md
│   └── review_template.csv
│
└── model/
    └── model_card.md

Update this structure if your actual repository contains different files.

🚀 How to Run the Dashboard

1. Clone the repository

git clone https://github.com/soujanyapyati/krishi-mitra-ai.git

2. Open the project folder

cd krishi-mitra-ai

3. Install dependencies

python -m pip install -r requirements.txt

If the requirements file is not complete, install the dashboard packages:

python -m pip install streamlit pandas plotly streamlit-option-menu

4. Run the dashboard

python -m streamlit run dashboard.py

The dashboard will open in your browser.

🌟 Expected Impact

KrishiMitra AI aims to:

- Make agricultural information more accessible.
- Reduce language barriers in digital agricultural assistance.
- Encourage technology adoption in farming.
- Support access to sustainable agricultural knowledge.
- Explore AI solutions for agriculture and rural communities.

🔮 Future Enhancements

- Connect the trained model for live question answering.
- Add verified agricultural knowledge from domain experts.
- Improve Kannada language response quality.
- Add voice-based farmer interaction.
- Integrate weather and crop information services.
- Publish model weights and documentation after successful export and validation.

👩‍💻 Project Information

Project: KrishiMitra AI
Domain: Artificial Intelligence and Agriculture
Languages: Kannada and English
Focus: Bilingual Agricultural Assistance

📌 Conclusion

KrishiMitra AI explores how customized AI models can make agricultural knowledge more accessible through bilingual interaction. By combining agricultural datasets, model fine-tuning, and data visualization, the project aims to contribute to more inclusive and technology-enabled farming support.

---

Built with 🌱 for smarter and more accessible agriculture.