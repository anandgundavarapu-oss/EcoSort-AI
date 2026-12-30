# EcoSort AI — Major Project Review 1 Presentation

## Slide 1 — Title

- **Project Title:** AI-Based Recycling & Waste Management
- **Application Name:** EcoSort AI
- Project team details
- Project guide details
- Institution and department
- Academic year

## Slide 2 — Introduction

- Importance of proper waste management.
- Environmental challenges caused by improper waste segregation.
- Difficulties associated with manual waste identification.
- Role of Artificial Intelligence in intelligent waste classification.

## Slide 3 — Problem Statement

- Improper segregation makes recycling difficult.
- Identifying recyclable materials manually can be time-consuming.
- Mixing different waste materials reduces recycling efficiency.
- There is a need for an accessible intelligent waste classification solution.

## Slide 4 — Project Objectives

- Develop an AI-based waste classification application.
- Identify six categories of waste using image classification.
- Provide recycling and disposal recommendations.
- Store classification records for future reference.
- Visualize waste classification statistics.

## Slide 5 — Proposed Solution

Explain EcoSort AI as an image-based waste classification and recycling guidance application.

**Main functions:**
- Upload a waste image.
- Classify the image using a trained AI model.
- Display the predicted category and confidence score.
- Provide recycling and disposal recommendations.
- Store results and display classification analytics.

## Slide 6 — System Architecture

Include the architecture diagram from `docs/system_architecture.md`.

Explain the major components:
- User interface.
- Image upload and preprocessing.
- MobileNetV2 classification model.
- Recycling recommendation engine.
- SQLite database.
- Classification history and analytics dashboard.

## Slide 7 — Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Main programming language |
| TensorFlow / Keras | Deep learning framework |
| MobileNetV2 | Image classification architecture |
| Streamlit | Web application |
| SQLite | Classification data storage |
| NumPy and Pillow | Image processing |
| Pandas and Plotly | Data analysis and visualization |
| Scikit-learn | Model evaluation |

## Slide 8 — Dataset

- **Dataset:** Garbage Classification Dataset.
- **Total images:** 2,527.
- **Training images:** 2,022.
- **Validation images:** 505.

**Six waste categories:**
1. Cardboard
2. Glass
3. Metal
4. Paper
5. Plastic
6. Trash

Explain how the dataset provides labelled images for supervised model training.

## Slide 9 — Proposed Methodology

Explain the development process:

1. Dataset collection and preparation.
2. Image preprocessing.
3. Training and validation data preparation.
4. MobileNetV2 transfer learning.
5. Model training and evaluation.
6. Integration of the trained model into Streamlit.
7. Database and recommendation integration.
8. Application testing.

## Slide 10 — AI Model and Transfer Learning

Explain the following concepts:

- **Convolutional Neural Network (CNN):** A neural network architecture commonly used for image recognition.
- **MobileNetV2:** A lightweight CNN architecture designed for efficient image processing.
- **Transfer Learning:** Reusing knowledge from a previously trained model and adapting it to a new classification task.
- **Input dimensions:** 224 × 224 × 3.
- **Output:** Six-class prediction using a softmax classification layer.

Explain how the model learns visual features and predicts the waste category.

## Slide 11 — Experimental Results

Present the model evaluation results.

| Evaluation Metric | Result |
|---|---:|
| Validation Accuracy | 85.54% |
| Macro F1-Score | 0.83 |
| Weighted F1-Score | 0.86 |

Explain:
- Accuracy measures the proportion of correct predictions.
- Macro F1-score gives equal importance to each category.
- Weighted F1-score accounts for the number of validation samples in each category.

Mention that these are preliminary validation results, not guaranteed real-world performance.

## Slide 12 — Confusion Matrix

Insert `results/confusion_matrix.png`.

Explain:
- What a confusion matrix represents.
- Correct predictions along the diagonal.
- Misclassifications outside the diagonal.
- Categories that are more difficult for the model to distinguish.

Use the actual confusion matrix to explain examples of correct and incorrect predictions.

## Slide 13 — Application Workflow

Present the complete user workflow:

1. User opens EcoSort AI.
2. User uploads a waste image.
3. Application preprocesses the image.
4. MobileNetV2 predicts the waste category.
5. Application displays the category and confidence.
6. Recycling recommendations are displayed.
7. Classification information is stored in SQLite.

## Slide 14 — Live Application Demonstration

Demonstrate the working application:

- Launch the Streamlit application.
- Upload a sample waste image.
- Show the predicted category.
- Explain the confidence score.
- Display recycling recommendations.
- Repeat with another waste category if time permits.

## Slide 15 — Database and Analytics Dashboard

Explain:

**SQLite Database**
- Stores classification records.
- Records category, confidence and timestamp.
- Maintains classification history.

**Analytics Dashboard**
- Displays total classifications.
- Shows average confidence.
- Visualizes category distribution.
- Uses stored classification records.

Show the working application where possible.

## Slide 16 — Testing and Validation

Explain the functional testing performed:

- Application startup.
- Image upload and classification.
- Testing with all six waste categories.
- Confidence score display.
- Recycling recommendation generation.
- SQLite record storage.
- Classification history.
- Persistence after application restart.
- Analytics dashboard operation.

Present the preliminary model evaluation results separately from functional application testing.

## Slide 17 — Product Backlog and Sprint 1 Progress

Present the project development status.

**Completed MVP features:**
- Project setup and dataset preparation.
- Model training and evaluation.
- Image preprocessing and classification.
- Streamlit application.
- Recycling recommendations.
- SQLite storage and history.
- Analytics dashboard.
- Technical documentation and testing.

**Planned improvements:**
- Improve classification performance.
- Expand waste categories.
- Improve user interface.
- Explore real-time camera classification.
- Explore IoT integration.

Clearly distinguish completed work from planned work.

## Slide 18 — Technology Readiness and Limitations

**Target TRL: 2–3**

Explain that the project has progressed from a defined technology concept to an experimental proof of concept with a working MVP.

**Current limitations:**
- Only six waste categories are supported.
- Performance depends on image quality.
- Dataset class distribution is imbalanced.
- Similar-looking waste materials may be misclassified.
- Real-world municipal deployment and field validation are not yet completed.

## Slide 19 — Future Scope and Conclusion

**Future Scope:**
- Expand the number of waste categories.
- Improve model accuracy and generalization.
- Test with diverse real-world waste images.
- Explore real-time camera detection.
- Investigate IoT-based smart waste-management integration.

**Conclusion:**

EcoSort AI demonstrates how deep learning and image classification can support waste identification and recycling awareness through an integrated software application.

The working MVP provides a foundation for further development and real-world validation.

## Slide 20 — References and Thank You

**References:**
- Garbage Classification Dataset — Kaggle.
- TensorFlow and Keras documentation.
- MobileNetV2 research and documentation.
- Streamlit documentation.
- Scikit-learn documentation.

**Thank You**

Questions and Discussion

---

**EcoSort AI — Major Project Review 1**