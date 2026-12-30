
# EcoSort AI — System Architecture

## Architecture Diagram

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

## Architecture Components

### 1. User Interface
Streamlit provides the interface for uploading waste images and viewing results.

### 2. Image Preprocessing
Uploaded images are converted to RGB format and resized to 224 × 224 pixels.

### 3. AI Classification
MobileNetV2 identifies the waste category using transfer learning.

### 4. Recommendation Engine
The system generates recycling, disposal and preparation recommendations.

### 5. Database
SQLite stores classification categories, confidence scores and timestamps.

### 6. Analytics Dashboard
The dashboard displays classification statistics, category distribution and historical records.

## System Workflow

1. User uploads a waste image.
2. The image is preprocessed.
3. MobileNetV2 predicts the waste category.
4. The application displays the category and confidence score.
5. The recommendation engine provides disposal guidance.
6. Classification information is stored in SQLite.
7. The analytics dashboard retrieves and displays stored records.
