
# ♻️ EcoSort AI
## AI-Based Recycling & Waste Management

### 1. Project Overview

EcoSort AI is an artificial intelligence-based waste classification and recycling recommendation system.

The application uses a deep learning model based on MobileNetV2 to identify different types of waste from uploaded images. It provides classification results, confidence scores and appropriate recycling or disposal recommendations.

The system also includes a dashboard to visualize waste classification statistics and maintain classification history during an application session.

### 2. Project Objectives

- Automate waste classification using artificial intelligence.
- Identify different waste categories from images.
- Provide recycling and disposal recommendations.
- Encourage proper waste segregation.
- Visualize waste classification statistics.
- Support environmentally responsible waste management.

### 3. Waste Categories

The system identifies six categories:

1. Cardboard
2. Glass
3. Metal
4. Paper
5. Plastic
6. Trash

### 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.11 |
| Deep Learning | TensorFlow / Keras |
| Model Architecture | MobileNetV2 |
| Web Application | Streamlit |
| Image Processing | Pillow, NumPy |
| Data Analysis | Pandas |
| Visualization | Plotly, Matplotlib |
| Model Evaluation | Scikit-learn |

### 5. System Features

#### AI Waste Classification
- Upload waste images.
- Predict the waste category.
- Display AI confidence scores.

#### Recycling Recommendations
- Identify whether waste is recyclable.
- Provide disposal instructions.
- Suggest preparation methods.
- Display environmental benefits.

#### Analytics Dashboard
- Total classified images.
- Average prediction confidence.
- Number of identified categories.
- Waste category distribution chart.

#### Classification History
- Display previously classified items.
- Show prediction confidence.
- Record classification timestamps.

### 6. AI Model Architecture

EcoSort AI uses MobileNetV2 with transfer learning.

The model uses pretrained ImageNet weights as a feature extractor and a custom classification layer to identify six waste categories.

Image input size: 224 × 224 pixels.

Output layer: Softmax classification with six categories.

### 7. Dataset Information

Dataset: Garbage Classification Dataset.

Source:
https://www.kaggle.com/datasets/asdasdasasdas/garbage-classification

Total images: 2,527.

Dataset categories:
- Cardboard
- Glass
- Metal
- Paper
- Plastic
- Trash

Dataset split:
- 80% Training
- 20% Validation

### 8. Model Evaluation

Validation accuracy: 85.54%.

| Category | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Cardboard | 0.86 | 0.93 | 0.90 |
| Glass | 0.84 | 0.89 | 0.87 |
| Metal | 0.78 | 0.85 | 0.82 |
| Paper | 0.98 | 0.88 | 0.93 |
| Plastic | 0.83 | 0.81 | 0.82 |
| Trash | 0.73 | 0.65 | 0.69 |

Macro F1-score: 0.83.

Weighted F1-score: 0.86.

Evaluation graph:
results/confusion_matrix.png

### 9. Project Structure

AI_Recycling_Waste_Management/
|
|-- app/
|   |-- main.py
|
|-- models/
|   |-- train_model.py
|   |-- evaluate_model.py
|   |-- waste_classifier.keras
|
|-- data/
|   |-- waste_dataset/
|
|-- utils/
|   |-- classifier.py
|   |-- preprocessing.py
|   |-- recommendations.py
|
|-- results/
|   |-- confusion_matrix.png
|   |-- evaluation_summary.txt
|
|-- uploads/
|-- README.md
|-- requirements.txt

### 10. Installation and Execution

Step 1: Clone or download the project.

Step 2: Create a virtual environment.

python3 -m venv venv

Step 3: Activate the environment.

macOS / Linux:

source venv/bin/activate

Windows:

venv\Scripts\activate

Step 4: Install dependencies.

pip install -r requirements.txt

Step 5: Run the application.

streamlit run app/main.py

Step 6: Open the local URL displayed in the terminal.

### 11. Model Training

To train the model again:

python models/train_model.py

### 12. Model Evaluation

To evaluate the trained model:

python models/evaluate_model.py

The evaluation script generates a confusion matrix and displays classification metrics.

### 13. Current Limitations

- Classification is limited to six waste categories.
- Prediction quality depends on image quality and dataset diversity.
- Plastic recyclability depends on local recycling facilities and plastic type.
- Classification history is currently maintained within the active application session.
- Validation performance may differ from real-world performance.

### 14. Future Enhancements

- Persistent database storage.
- Real-time camera-based waste detection.
- More waste categories.
- Improved model accuracy using larger datasets.
- Smart waste-bin integration using IoT.
- Location-aware recycling facility recommendations.
- Mobile application integration.

### 15. Project Status

Current Development Stage: Working MVP.

Technology Readiness Level: Targeting TRL 2–3 for Internal Review 1, subject to project validation.

---

**EcoSort AI — Towards Smarter and Sustainable Waste Management.**
