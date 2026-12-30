# EcoSort AI — Software Test Cases

## 1. Introduction

This document describes the functional testing and model evaluation of the EcoSort AI application.

The purpose of testing is to verify that the application performs its core functions correctly, including image uploading, AI-based waste classification, recycling recommendations, database storage and analytics.

## 2. Test Environment

| Component | Specification |
|---|---|
| Operating System | macOS |
| Programming Language | Python 3.11 |
| Application Framework | Streamlit |
| AI Framework | TensorFlow / Keras |
| Database | SQLite |
| AI Model | MobileNetV2 |
| Image Processing | Pillow |

## 3. Functional Test Cases

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC01 | Open EcoSort AI | Application loads successfully |
| TC02 | Upload JPG image | Image is accepted |
| TC03 | Upload PNG image | Image is accepted |
| TC04 | Upload unsupported file | File is rejected or handled appropriately |
| TC05 | Classify cardboard image | Cardboard prediction is displayed |
| TC06 | Classify glass image | Glass prediction is displayed |
| TC07 | Classify metal image | Metal prediction is displayed |
| TC08 | Classify paper image | Paper prediction is displayed |
| TC09 | Classify plastic image | Plastic prediction is displayed |
| TC10 | Classify trash image | Trash prediction is displayed |
| TC11 | Display confidence | Confidence percentage is shown |
| TC12 | Display recommendation | Relevant recycling guidance is shown |
| TC13 | Save classification | Record is stored in SQLite |
| TC14 | Restart application | Previously saved records remain available |
| TC15 | Open analytics dashboard | Statistics and visualizations are displayed |
| TC16 | Open classification history | Previously stored records are displayed |

## 4. Functional Testing Results

The following functional areas have been tested during MVP verification:

| Testing Area | Result |
|---|---|
| Application startup | Successful |
| Image upload and classification | Successful |
| Six-category classification testing | Completed |
| Confidence score display | Verified |
| Recycling recommendation | Verified |
| SQLite record storage | Verified |
| Classification history | Verified |
| Database persistence after restart | Verified |
| Analytics dashboard | Verified |

Note: These results represent the functional checks performed during MVP testing. They do not imply that every possible input or edge case has been tested.

## 5. AI Model Evaluation

The trained MobileNetV2 model was evaluated using a validation dataset containing 505 images.

| Evaluation Metric | Result |
|---|---:|
| Validation Accuracy | 85.54% |
| Macro F1-Score | 0.83 |
| Weighted F1-Score | 0.86 |

Additional evaluation measures include:

- Precision
- Recall
- F1-score
- Confusion matrix

These measures help assess the model's classification performance across different waste categories.

## 6. Testing Summary

The EcoSort AI application has undergone functional testing of its major MVP components.

The testing verified image-based classification, recycling recommendation generation, SQLite database storage, classification history, application restart persistence and analytics display.

The model evaluation results indicate that the trained model provides a foundation for automated waste classification.

## 7. Limitations

- Model performance depends on input image quality.
- The current model supports six waste categories.
- Classification confidence is not a guarantee of prediction correctness.
- Similar-looking waste materials may be misclassified.
- Further testing with diverse real-world images is required.

## 8. Conclusion

The functional testing demonstrates that the core EcoSort AI MVP features operate as expected in the tested scenarios.

Further testing and model improvements can enhance reliability and classification performance.

---

**EcoSort AI — Software Test Cases**