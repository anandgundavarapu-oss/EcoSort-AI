# EcoSort AI — Project Workflow

## 1. Introduction

EcoSort AI follows a systematic workflow that combines image processing, artificial intelligence, recycling recommendations, database management and data visualization.

## 2. System Workflow Diagram

```mermaid
flowchart TD
    A[User Opens Application] --> B[Upload Waste Image]
    B --> C[Validate Image Format]
    C --> D[Image Preprocessing]
    D --> E[MobileNetV2 AI Model]
    E --> F[Predict Waste Category]
    F --> G[Calculate Confidence Score]
    G --> H[Display Classification Result]
    H --> I[Recycling Recommendation Engine]
    I --> J[Display Recycling Guidance]
    G --> K[Store Result in SQLite]
    K --> L[Classification History]
    K --> M[Analytics Dashboard]
    L --> N[Final User Interface]
    M --> N
    J --> N
```

## 3. Detailed Workflow

### 3.1 User Interaction

The user opens the EcoSort AI web application and uploads an image of waste.

### 3.2 Image Input

The application accepts supported JPG, JPEG and PNG image formats.

### 3.3 Image Preprocessing

The uploaded image undergoes:
- RGB conversion.
- Image resizing to 224 × 224 pixels.
- Conversion into a numerical array.
- Preparation for model prediction.

### 3.4 AI-Based Classification

The preprocessed image is passed to the trained MobileNetV2 model.

The model predicts one of six waste categories:

- Cardboard
- Glass
- Metal
- Paper
- Plastic
- Trash

### 3.5 Confidence Calculation

The system obtains the model's predicted probability and displays it as a confidence percentage.

### 3.6 Recycling Recommendation

Based on the predicted category, the recommendation module provides:

- Recyclability information.
- Disposal instructions.
- Preparation guidelines.
- Environmental benefits.

### 3.7 Database Storage

The classification result is saved in SQLite with:

- Record ID.
- Waste category.
- Confidence score.
- Timestamp.

### 3.8 Analytics Dashboard

The application retrieves stored records and presents information such as:

- Total classifications.
- Average confidence.
- Number of identified categories.
- Waste category distribution.

### 3.9 Classification History

The user can view previously classified waste items, including their confidence scores and timestamps.

### 3.10 Final Output

The application provides an integrated waste classification and recycling guidance experience through an interactive web interface.

## 4. Expected Outcome

The workflow enables users to identify waste materials, understand appropriate disposal methods and access classification statistics.

It provides a foundation for smarter and more sustainable waste management.

---

**EcoSort AI — Towards Smarter and Sustainable Waste Management.**