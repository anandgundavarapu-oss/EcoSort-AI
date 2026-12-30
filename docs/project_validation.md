# EcoSort AI — Project Validation Document

## 1. Project Overview

- **Project Title:** AI-Based Recycling & Waste Management
- **Application Name:** EcoSort AI
- **Project Domain:** Artificial Intelligence, Deep Learning and Sustainable Waste Management
- **Project Type:** AI-Based Web Application

## 2. Problem Identification

Improper waste segregation is a major environmental challenge. Recyclable and non-recyclable materials are frequently mixed together, making waste collection, sorting and recycling more difficult.

Manual waste classification can also be time-consuming and inconsistent.

EcoSort AI aims to address this problem through an intelligent image-based waste classification and recycling recommendation system.

## 3. Proposed Solution

The proposed system uses a MobileNetV2 deep learning model with transfer learning to classify uploaded waste images into six categories.

Based on the predicted category, the application provides relevant recycling and disposal recommendations.

The application also stores classification records and presents waste classification statistics through an analytics dashboard.

## 4. Technical Validation

The prototype has been developed using the following components:

| Component | Implementation |
|---|---|
| AI Architecture | MobileNetV2 |
| Learning Approach | Transfer Learning |
| Deep Learning Framework | TensorFlow / Keras |
| Dataset | Garbage Classification Dataset |
| Dataset Size | 2,527 images |
| Waste Categories | 6 |
| Web Framework | Streamlit |
| Database | SQLite |
| Recommendation Engine | Python |
| Analytics | Pandas and Plotly / Matplotlib |

## 5. Preliminary Experimental Results

The trained model was evaluated using a validation dataset containing 505 images.

| Evaluation Metric | Result |
|---|---:|
| Total Dataset Images | 2,527 |
| Waste Categories | 6 |
| Training Images | 2,022 |
| Validation Images | 505 |
| Validation Accuracy | 85.54% |
| Macro F1-Score | 0.83 |
| Weighted F1-Score | 0.86 |

These results provide preliminary evidence of the model's ability to classify waste images.

## 6. MVP Validation

The following application features have been implemented and functionally tested:

| Feature | Validation Status |
|---|---|
| Image upload | Verified |
| AI-based waste classification | Verified |
| Six-category testing | Completed |
| Confidence score display | Verified |
| Recycling recommendations | Verified |
| SQLite classification storage | Verified |
| Classification history | Verified |
| Database persistence after restart | Verified |
| Analytics dashboard | Verified |

The functional testing demonstrates that the major MVP components operate together as an integrated application in the tested scenarios.

## 7. Technology Readiness Assessment

**Target Technology Readiness Level (TRL): 2–3**

The project has progressed from a defined technology concept to an experimental proof of concept with a working software prototype.

The current implementation demonstrates the technical feasibility of:

- Image-based waste classification.
- AI-generated category predictions.
- Recycling and disposal recommendations.
- Classification record management.
- Waste classification analytics.

The prototype has been tested in a controlled development environment.

However, it has not yet undergone real-world municipal waste-management deployment or field validation.

## 8. Current Limitations

- The current model supports only six waste categories.
- Classification performance depends on image quality and lighting conditions.
- The dataset has an imbalanced class distribution.
- Similar-looking waste materials may be misclassified.
- Real-world deployment and field validation have not been completed.
- Further testing with diverse waste images is required.

## 9. Validation Status

The EcoSort AI technical prototype has been implemented, evaluated and functionally tested.

The project provides preliminary experimental and functional evidence for the proposed solution.

Formal project validation and approval remain subject to review and confirmation by the project guide.

## 10. Future Validation Activities

1. Conduct additional testing using diverse real-world waste images.
2. Collect feedback from potential users.
3. Improve classification accuracy and model generalization.
4. Evaluate application usability.
5. Explore practical deployment possibilities.
6. Investigate integration with smart waste-management systems.

## 11. Conclusion

EcoSort AI demonstrates the feasibility of combining deep learning, image processing and database management to support intelligent waste classification and recycling awareness.

The current MVP establishes a foundation for further development, experimentation and real-world validation.

---

**EcoSort AI — Project Validation Document**