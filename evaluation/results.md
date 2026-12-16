# KrishiMitra AI – Evaluation Results

## Evaluation Status

Evaluation is pending until the trained model has been tested.

## Evaluation Setup

- Test cases: evaluation/test_cases.json
- Languages: Kannada and English
- Domains: Five agricultural domains
- Baseline: Original Gemma 3 4B model
- Fine-tuned model: KrishiMitra AI

## Metrics to Record

| ID | Language | Domain | Question | Expected Answer Points |
|---|---|---|---|---|
| EN001 | English | Soil Science | How can farmers improve soil fertility naturally? | Test soil before applying nutrients; use suitable organic compost; practice crop rotation; maintain balanced soil nutrients. |
| KN001 | Kannada | Soil Science | ಮಣ್ಣಿನ ಫಲವತ್ತತೆಯನ್ನು ನೈಸರ್ಗಿಕವಾಗಿ ಹೇಗೆ ಹೆಚ್ಚಿಸಬಹುದು? | ಮಣ್ಣಿನ ಪರೀಕ್ಷೆ ಮಾಡಿಸುವುದು; ಸೂಕ್ತ ಸಾವಯವ ಗೊಬ್ಬರ ಬಳಸುವುದು; ಬೆಳೆ ಪರಿವರ್ತನೆ ಮಾಡುವುದು. |
| EN002 | English | Irrigation Water | How can farmers reduce water wastage during irrigation? | Use suitable irrigation methods; monitor soil moisture; avoid unnecessary watering. |
| KN002 | Kannada | Irrigation Water | ನೀರಾವರಿ ಸಮಯದಲ್ಲಿ ನೀರಿನ ವ್ಯರ್ಥವನ್ನು ಹೇಗೆ ಕಡಿಮೆ ಮಾಡಬಹುದು? | ಸೂಕ್ತ ನೀರಾವರಿ ವಿಧಾನ ಬಳಸುವುದು; ಮಣ್ಣಿನ ತೇವಾಂಶ ಪರಿಶೀಲಿಸುವುದು; ಅಗತ್ಯವಿಲ್ಲದ ನೀರುಣಿಸುವುದನ್ನು ತಪ್ಪಿಸುವುದು. |
| EN003 | English | Pest Disease Management | What should a farmer do after noticing unusual spots on crop leaves? | Inspect affected plants; identify the possible cause; seek qualified agricultural advice; avoid unverified pesticide use. |
| KN003 | Kannada | Pest Disease Management | ಬೆಳೆಗಳ ಎಲೆಗಳಲ್ಲಿ ಅಸಾಮಾನ್ಯ ಕಲೆಗಳು ಕಂಡುಬಂದರೆ ರೈತರು ಏನು ಮಾಡಬೇಕು? | ಬಾಧಿತ ಸಸ್ಯಗಳನ್ನು ಪರಿಶೀಲಿಸುವುದು; ಸಂಭವನೀಯ ಕಾರಣವನ್ನು ಗುರುತಿಸುವುದು; ಕೃಷಿ ತಜ್ಞರ ಸಲಹೆ ಪಡೆಯುವುದು. |
| EN004 | English | Organic Sustainable | What are the benefits of compost in organic farming? | Adds organic matter to soil; improves soil structure; supports nutrient availability. |
| KN004 | Kannada | Organic Sustainable | ಸಾವಯವ ಕೃಷಿಯಲ್ಲಿ ಕಾಂಪೋಸ್ಟ್ ಗೊಬ್ಬರದ ಪ್ರಯೋಜನವೇನು? | ಮಣ್ಣಿನ ಸಾವಯವ ಪದಾರ್ಥ ಹೆಚ್ಚಿಸಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ; ಮಣ್ಣಿನ ರಚನೆಯನ್ನು ಸುಧಾರಿಸುತ್ತದೆ; ಪೋಷಕಾಂಶಗಳ ಲಭ್ಯತೆಯನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ. |
| EN005 | English | Crop Farming | Why is crop rotation useful for farmers? | Can help maintain soil fertility; can interrupt some pest and disease cycles; supports sustainable crop management. |
| KN005 | Kannada | Crop Farming | ಬೆಳೆ ಪರಿವರ್ತನೆ ರೈತರಿಗೆ ಹೇಗೆ ಸಹಾಯ ಮಾಡುತ್ತದೆ? | ಮಣ್ಣಿನ ಫಲವತ್ತತೆಯನ್ನು ಕಾಪಾಡಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ; ಕೆಲವು ಕೀಟ ಮತ್ತು ರೋಗ ಚಕ್ರಗಳನ್ನು ಕಡಿಮೆ ಮಾಡಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ; ಸುಸ್ಥಿರ ಕೃಷಿಗೆ ಬೆಂಬಲ ನೀಡುತ್ತದೆ. |

## Evaluation Procedure

1. Submit the same questions to both models.
2. Save their responses.
3. Assess each response using the same rubric.
4. Record results and examples.
5. Compare baseline and fine-tuned performance.

## Final Findings

Add actual measured results after evaluation.

Do not report unverified accuracy, improvement or performance claims.
