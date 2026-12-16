# KrishiMitra AI – System Architecture

## 1. Overview

KrishiMitra AI is a bilingual agricultural AI assistant designed to provide accessible farming information in Kannada and English.

## 2. System Components

- Dataset generation using Adaption Labs.
- Agricultural instruction data preparation.
- Domain and diversity dataset expansion.
- AutoScientist training optimization.
- Google Gemma 3 4B base model.
- Supervised Fine-Tuning (SFT).
- Low-Rank Adaptation (LoRA).
- Bilingual model evaluation.

## 3. Supported Domains

1. Crop Farming
2. Irrigation and Water Management
3. Organic and Sustainable Agriculture
4. Pest and Disease Management
5. Soil Science

## 4. Languages

- Kannada
- English

## 5. Architecture Workflow

Farmer Question
       |
       v
Language and Query Input
       |
       v
Agricultural AI Model
       |
       v
Agricultural Knowledge Response
       |
       v
Kannada or English Output

## 6. Model Development Workflow

Agricultural Intent
       |
       v
Dataset Generation
       |
       v
Dataset Expansion
       |
       v
AutoScientist
       |
       v
Gemma 3 4B + LoRA Training
       |
       v
Model Evaluation
       |
       v
Model Release

## 7. Safety

The assistant is intended to provide general agricultural information. High-impact decisions involving pesticides, crop diseases and chemical applications should be verified with qualified agricultural experts.

## 8. Deployment

The final deployment method and application interface will be documented after implementation.
flowchart TD
    A["Farmer Questions"] --> B["Kannada / English Input"]
    B --> C["Agricultural Intent Dataset"]
    C --> D["Adaption Dataset Expansion"]
    D --> E["AutoScientist"]
    E --> F["Gemma 3 4B"]
    F --> G["SFT + LoRA Training"]
    G --> H["Trained KrishiMitra AI"]
    H --> I["Kannada and English Evaluation"]
    I --> J["Model Documentation and Release"]

