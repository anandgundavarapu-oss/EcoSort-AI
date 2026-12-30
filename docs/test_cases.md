
# EcoSort AI — Software Test Cases

## 1. Introduction

This document describes the functional testing performed on the EcoSort AI application.

## 2. Test Environment

- Operating System: macOS
- Programming Language: Python 3.11
- Application Framework: Streamlit
- AI Framework: TensorFlow / Keras
- Database: SQLite
- AI Model: MobileNetV2

## 3. Functional Test Cases

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC01 | Open EcoSort AI | Application loads successfully |
| TC02 | Upload JPG image | Image is accepted |
| TC03 | Upload PNG image | Image is accepted |
| TC04 | Upload unsupported file | File is rejected |
| TC05 | Classify cardboard image | Cardboard prediction is displayed |
| TC06 | Classify glass image | Glass prediction is displayed |
| TC07 | Classify metal image | Metal prediction is displayed |
| TC08 | Classify paper image | Paper prediction is displayed |
| TC09 | Classify plastic image | Plastic prediction is displayed |
| TC10 | Classify trash image | Trash prediction is displayed |
| TC11 | Display confidence | Confidence percentage is shown |
| TC12 | Display recommendation | Disposal guidance is shown |
| TC13 | Save classification | Record is stored in SQLite |
| TC14 | Restart application | Previously saved records remain |
| TC15 | Open analytics dashboard | Statistics and chart are displayed |
| TC16 | Open classification history | Stored records are displayed |

## 4. Model Evaluation

Validation dataset: 505 images.

Validation accuracy: 85.54%.

Macro F1-score: 0.83.

Weighted F1-score: 0.86.

## 5. Testing Summary

The application has been tested for image uploading, waste classification, recommendation generation, database storage, application restart persistence and analytics display.

The model has been evaluated using precision, recall, F1-score and a confusion matrix.

## 6. Limitations

- Model performance depends on input image quality.
- The model currently supports six waste categories.
- Classification confidence is not a guarantee of prediction correctness.
- Further real-world testing is required.
