# EcoSort AI — System Architecture

## 1. Architecture Overview

EcoSort AI is an AI-powered recycling and waste management application that classifies waste images and provides category-specific recycling and disposal recommendations.

The system uses a Streamlit web interface, MobileNetV2-based image classification, a recommendation engine and an SQLite database.

## 2. Architecture Diagram

```mermaid
flowchart TD
    A[User] --> B[Streamlit Web Application]

    B --> C[Upload Waste Image]

    C --> D[Image Preprocessing]
    D --> E[Resize to 224 x 224]
    E --> F[MobileNetV2 AI Model]

    F --> G[Waste Classification]
    G --> H[Confidence Score]

    G --> I[Recycling Recommendation Engine]

    I --> J[Disposal Instructions]
    I --> K[Preparation Guidelines]
    I --> L[Environmental Benefits]

    G --> M[SQLite Database]
    H --> M

    M --> N[Classification History]
    M --> O[Analytics Dashboard]

    N --> B
    O --> B
```

## 3. Architecture Components

### 3.1 User Interface

Streamlit provides the web interface through which users upload waste images, view classification results, access recycling recommendations and explore analytics.

### 3.2 Image Preprocessing

Uploaded images are converted into RGB format and resized to 224 × 224 pixels before being passed to the trained AI model.

### 3.3 AI Classification Model

MobileNetV2 is used with transfer learning to identify waste categories.

The model supports six waste categories:

- Cardboard
- Glass
- Metal
- Paper
- Plastic
- Trash

The application displays the predicted category and its confidence score.

### 3.4 Recycling Recommendation Engine

The recommendation engine uses the predicted waste category to provide relevant information, including:

- Disposal instructions
- Preparation guidelines
- Recycling suggestions
- Environmental benefits

### 3.5 Database Management

SQLite is used to store classification records, including:

- Classification ID
- Predicted waste category
- Confidence score
- Timestamp

### 3.6 Analytics Dashboard

The analytics dashboard retrieves stored classification records and presents useful information such as:

- Total classifications
- Waste category distribution
- Classification history
- Statistical visualizations

## 4. System Workflow

1. The user opens the EcoSort AI application.
2. The user uploads a waste image.
3. The application preprocesses the image.
4. MobileNetV2 predicts the waste category.
5. The predicted category and confidence score are displayed.
6. The recommendation engine provides relevant recycling and disposal guidance.
7. Classification information is stored in the SQLite database.
8. The analytics dashboard retrieves and displays the stored information.

## 5. Technologies Used

| Component | Technology |
|---|---|
| User Interface | Streamlit |
| Programming Language | Python |
| AI Model | MobileNetV2 |
| Deep Learning Framework | TensorFlow / Keras |
| Image Processing | Pillow |
| Database | SQLite |
| Data Analysis | Pandas |
| Visualization | Plotly / Matplotlib |

## 6. Architecture Summary

EcoSort AI integrates artificial intelligence, image processing, database management and data visualization into a single waste classification application.

The architecture enables users to identify waste categories, receive recycling guidance and monitor classification history through an interactive interface.