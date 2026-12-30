# EcoSort AI — User Stories

## 1. Introduction

User stories describe the functional requirements of EcoSort AI from the perspective of its intended users.

They help define the application's expected behaviour and provide acceptance criteria for validating its features.

## 2. User Stories

### US01 — Upload Waste Image

As a user, I want to upload an image of waste so that the application can analyse it.

**Acceptance Criteria:**
- The application supports JPG, JPEG and PNG image formats.
- The uploaded image is displayed in the application.
- Unsupported or invalid image files are handled appropriately.

### US02 — Classify Waste

As a user, I want the AI system to identify the waste category so that I can understand the type of material.

**Acceptance Criteria:**
- The system preprocesses the uploaded image before classification.
- The trained MobileNetV2 model analyses the image.
- The system predicts one of the six supported categories:
  - Cardboard
  - Glass
  - Metal
  - Paper
  - Plastic
  - Trash
- The predicted category is displayed to the user.

### US03 — View Confidence Score

As a user, I want to see the AI confidence score so that I can understand how confident the model is about its prediction.

**Acceptance Criteria:**
- A confidence percentage is displayed after classification.
- The confidence score corresponds to the model's predicted category.
- The score is presented clearly alongside the prediction.

### US04 — Receive Recycling Recommendations

As a user, I want recycling and disposal guidance so that I can dispose of waste responsibly.

**Acceptance Criteria:**
- Recommendations are based on the predicted waste category.
- The system displays relevant recyclability information.
- Disposal and preparation instructions are provided.
- Environmental benefits are explained where applicable.

### US05 — Save Classification Records

As a user, I want classification results to be stored so that previous results can be accessed later.

**Acceptance Criteria:**
- Classification results are stored in an SQLite database.
- Each classification record contains its ID, predicted category, confidence score and timestamp.
- Stored records remain available after application restarts.

### US06 — View Classification History

As a user, I want to view previous classifications so that I can review earlier results.

**Acceptance Criteria:**
- Previously stored classification records are displayed.
- Each record shows its category, confidence score and timestamp.
- Historical records remain available after restarting the application.

### US07 — View Analytics Dashboard

As a user, I want to view waste classification statistics so that I can understand the distribution of classified waste.

**Acceptance Criteria:**
- The dashboard displays the total number of classifications.
- The average classification confidence is displayed.
- Waste category distribution is visualized.
- Analytics are based