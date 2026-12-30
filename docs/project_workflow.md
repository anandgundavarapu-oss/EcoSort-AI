
# EcoSort AI — Project Workflow

## 1. User Interaction
The user opens the EcoSort AI web application and uploads an image of waste.

## 2. Image Input
The application accepts JPG, JPEG and PNG images.

## 3. Image Preprocessing
The uploaded image undergoes:
- RGB conversion.
- Image resizing to 224 × 224 pixels.
- Conversion into a numerical array.

## 4. AI-Based Classification
The preprocessed image is passed to the trained MobileNetV2 model.

The model predicts one of six waste categories:
- Cardboard
- Glass
- Metal
- Paper
- Plastic
- Trash

## 5. Confidence Calculation
The system obtains the model's predicted probability and displays it as a confidence percentage.

## 6. Recycling Recommendation
Based on the predicted category, the recommendation module provides:
- Recyclability information.
- Disposal instructions.
- Preparation guidelines.
- Environmental benefits.

## 7. Database Storage
The classification result is saved in SQLite with:
- Record ID.
- Waste category.
- Confidence score.
- Timestamp.

## 8. Analytics Dashboard
The application retrieves stored records and calculates:
- Total classifications.
- Average confidence.
- Number of identified categories.
- Waste category distribution.

## 9. Classification History
The user can view previously classified waste items, including their confidence scores and timestamps.

## 10. Final Output
The application provides an integrated waste classification and recycling guidance experience.

---

**EcoSort AI — Towards Smarter and Sustainable Waste Management.**
