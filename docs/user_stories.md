
# EcoSort AI — User Stories

## 1. Introduction

User stories describe the functional requirements of EcoSort AI from the perspective of its users.

## 2. User Stories

### US01 — Upload Waste Image
As a user, I want to upload an image of waste so that the application can analyse it.

**Acceptance Criteria:**
- The application accepts JPG, JPEG and PNG images.
- The uploaded image is displayed to the user.

### US02 — Classify Waste
As a user, I want the AI system to identify the waste category so that I can understand what material I have.

**Acceptance Criteria:**
- The system analyses the uploaded image.
- It predicts one of six supported categories.
- It displays the predicted category.

### US03 — View Confidence Score
As a user, I want to see the AI confidence score so that I can understand the model's prediction confidence.

**Acceptance Criteria:**
- A confidence percentage is displayed after classification.

### US04 — Receive Recycling Recommendations
As a user, I want recycling and disposal guidance so that I can dispose of waste responsibly.

**Acceptance Criteria:**
- The system displays recyclability information.
- It provides disposal and preparation instructions.

### US05 — Save Classification Records
As a user, I want classification results to be stored so that I can access previous results.

**Acceptance Criteria:**
- Results are saved in SQLite.
- Each record contains a category, confidence score and timestamp.

### US06 — View Classification History
As a user, I want to view previous classifications so that I can review earlier results.

**Acceptance Criteria:**
- Previously stored records are displayed.
- Records remain available after restarting the application.

### US07 — View Analytics
As a user, I want to view waste classification statistics so that I can understand the distribution of classified waste.

**Acceptance Criteria:**
- Total classifications are displayed.
- Average confidence is displayed.
- Category distribution is visualized.

## 3. Summary

These user stories define the main functional capabilities of the EcoSort AI MVP.

---

**EcoSort AI — User Stories**
