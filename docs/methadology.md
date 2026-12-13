# KrishiMitra AI – Development Methodology

## 1. Project Objective

Build a bilingual agricultural question-answering model that can assist farmers with common farming-related questions.

## 2. Dataset Generation

The initial dataset was generated using the Invent a Dataset feature in Adaption Labs.

Dataset name: krishi_mitra_agri_qa

Initial dataset size: 1,000 rows

Languages: Kannada and English

Initial platform-reported quality score: 7.5

Initial platform-reported grade: B

## 3. Dataset Domains

- Crop Farming
- Irrigation Water
- Organic Sustainable Agriculture
- Pest and Disease Management
- Soil Science

## 4. Dataset Expansion

The workflow includes:
- Domain dataset expansion
- Diversity dataset expansion

The final number of usable training examples will be recorded after checking the generated dataset.

## 5. Base Model

Google Gemma 3 4B.

## 6. Training Configuration

- Training method: Supervised Fine-Tuning (SFT)
- Fine-tuning: LoRA
- Epochs: 1
- Learning rate: 0.00001
- LoRA rank: 16
- LoRA alpha: 32
- LoRA dropout: 0

## 7. Adaptive Optimization

Adaption AutoScientist is used to optimize the training process and training configuration.

## 8. Evaluation

The model will be evaluated on:
- Kannada question understanding
- English question understanding
- Agricultural relevance
- Factual consistency
- Safety and reliability

Actual results will be documented after testing.

## 9. Reproducibility

The final model configuration, dataset information, evaluation procedure and model release details will be documented when available.
