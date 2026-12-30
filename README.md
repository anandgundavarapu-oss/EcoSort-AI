# ♻️ EcoSort AI
### AI-Based Recycling & Waste Management System

**Smart waste classification. Better recycling decisions. A cleaner future.**

EcoSort AI is an AI-powered waste classification and recycling recommendation system that uses deep learning to identify waste materials from uploaded images and provide appropriate recycling and disposal guidance.

Built using **MobileNetV2, TensorFlow/Keras and Streamlit**, EcoSort AI combines image classification, recycling recommendations and waste analytics in one application.

---

## 🚀 Key Features

- **AI Waste Classification:** Automatically identifies waste from uploaded images.
- **Six Waste Categories:** Cardboard, Glass, Metal, Paper, Plastic and Trash.
- **Confidence Scores:** Displays the model's prediction confidence.
- **Recycling Recommendations:** Provides disposal instructions and recycling guidance.
- **Analytics Dashboard:** Visualizes classification statistics and category distribution.
- **Classification History:** Displays previously classified items during the active application session.

## 🗂️ Supported Waste Categories

| Category | Description |
|---|---|
| Cardboard | Cardboard boxes and packaging |
| Glass | Glass bottles and containers |
| Metal | Metal cans and objects |
| Paper | Paper products and sheets |
| Plastic | Plastic bottles and packaging |
| Trash | General non-recyclable waste |

## 🏗️ System Architecture

The following architecture illustrates the complete EcoSort AI workflow, from image upload to waste classification, recycling recommendations and analytics.

```mermaid
flowchart TD
    A[User] --> B[Streamlit Web Application]
    B --> C[Image Upload]
    C --> D[Image Preprocessing]
    D --> E[MobileNetV2 AI Model]
    E --> F[Waste Classification]
    F --> G[Predicted Category and Confidence]

    G --> H[Recycling Recommendation Engine]
    G --> I[SQLite Database]

    H --> J[Disposal and Recycling Guidance]
    I --> K[Classification History]
    K --> L[Analytics Dashboard]
    J --> B
    L --> B
```

### System Workflow

1. User uploads a waste image.
2. Image preprocessing prepares the input.
3. MobileNetV2 extracts image features.
4. The classification layer predicts the waste category.
5. The application displays the result and confidence score.
6. The recommendation module provides disposal guidance.
7. Classification statistics are updated.

For detailed architecture documentation, see [System Architecture](docs/system_architecture.md).

## 🧠 AI Model Architecture

EcoSort AI uses **MobileNetV2 Transfer Learning**.

- Pretrained ImageNet weights.
- Custom classification layers.
- Input image dimensions: 224 × 224 pixels.
- Output: Six-class Softmax classification.

## 🛠️ Technology Stack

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
| Database | SQLite |

## 📊 Dataset Information

**Dataset:** Garbage Classification Dataset

**Source:** [Kaggle – Garbage Classification](https://www.kaggle.com/datasets/asdasdasasdas/garbage-classification)

- Total images: 2,527
- Training images: 2,022
- Validation images: 505
- Number of categories: 6

## 📈 Model Evaluation Results

**Validation Accuracy: 85.54%**

| Category | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Cardboard | 0.86 | 0.93 | 0.90 |
| Glass | 0.84 | 0.89 | 0.87 |
| Metal | 0.78 | 0.85 | 0.82 |
| Paper | 0.98 | 0.88 | 0.93 |
| Plastic | 0.83 | 0.81 | 0.82 |
| Trash | 0.73 | 0.65 | 0.69 |

| Metric | Score |
|---|---:|
| Macro F1-score | 0.83 |
| Weighted F1-score | 0.86 |

### Confusion Matrix

![EcoSort AI Confusion Matrix](results/confusion_matrix.png)

## 📁 Project Structure

```text
AI_Recycling_Waste_Management/
│
├── app/
│   └── main.py
│
├── data/
│   └── waste_dataset/
│       ├── cardboard/
│       ├── glass/
│       ├── metal/
│       ├── paper/
│       ├── plastic/
│       └── trash/
│
├── docs/
│   ├── product_backlog.md
│   ├── project_objectives.md
│   ├── project_validation.md
│   ├── project_workflow.md
│   ├── review1_presentation_outline.md
│   ├── sprint_backlog.md
│   ├── system_architecture.md
│   ├── technology_stack.md
│   ├── test_cases.md
│   └── user_stories.md
│
├── models/
│   ├── train_model.py
│   ├── evaluate_model.py
│   └── waste_classifier.keras
│
├── results/
│   ├── confusion_matrix.png
│   └── evaluation_summary.txt
│
├── utils/
│   ├── classifier.py
│   ├── database.py
│   ├── preprocessing.py
│   └── recommendations.py
│
├── requirements.txt
└── README.md
```

## 💻 Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/anandgundavarapu-oss/EcoSort-AI.git
cd EcoSort-AI
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
```

### 3. Activate the Environment

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
streamlit run app/main.py
```

Open the local URL displayed in your terminal.

## 🔬 Model Training and Evaluation

To train the model:

```bash
python models/train_model.py
```

To evaluate the model:

```bash
python models/evaluate_model.py
```

The evaluation script generates classification metrics and a confusion matrix.

## ⚠️ Current Limitations

- Classification is limited to six waste categories.
- Prediction quality depends on image quality and dataset diversity.
- Plastic recyclability varies depending on plastic type and local facilities.
- Classification history is maintained within the active application session.
- Validation performance may differ from real-world performance.

## 🔮 Future Enhancements

- Persistent database storage.
- Real-time camera-based waste detection.
- Additional waste categories.
- Improved accuracy using larger and more diverse datasets.
- IoT-enabled smart waste bins.
- Location-aware recycling facility recommendations.
- Mobile application integration.

## 📌 Project Status

| Attribute | Status |
|---|---|
| Development Stage | Working MVP |
| Model | Trained |
| Waste Categories | 6 |
| Validation Accuracy | 85.54% |
| Review Target | TRL 2–3 |

*Technology Readiness Level is a project target for Internal Review 1, subject to project validation.*

## 👨‍💻 Developer

**ANAND G**

GitHub: [@anandgundavarapu-oss](https://github.com/anandgundavarapu-oss)

**Project Repository:** [EcoSort-AI](https://github.com/anandgundavarapu-oss/EcoSort-AI)

---

### ♻️ EcoSort AI
**Towards Smarter and Sustainable Waste Management.**