# EcoSort AI — Technology Stack

## 1. Introduction

EcoSort AI uses a combination of artificial intelligence, deep learning, image processing, database management and data visualization technologies to develop an intelligent waste classification and recycling recommendation application.

## 2. Programming Language

**Python 3.11**

Python is the primary programming language used for:

- Application development.
- Image preprocessing.
- AI model integration.
- Database operations.
- Data analysis.

## 3. Deep Learning Framework

**TensorFlow and Keras**

TensorFlow and Keras are used to:

- Develop the waste classification model.
- Implement transfer learning.
- Train and evaluate the model.
- Load the trained model for application predictions.

## 4. AI Architecture

**MobileNetV2**

MobileNetV2 is a lightweight convolutional neural network used for image classification.

EcoSort AI uses transfer learning with a pretrained MobileNetV2 architecture to identify waste materials.

**Model Configuration:**

| Parameter | Value |
|---|---|
| Architecture | MobileNetV2 |
| Input Dimensions | 224 × 224 × 3 |
| Output Classes | 6 |
| Learning Approach | Transfer Learning |
| Framework | TensorFlow / Keras |

**Supported Categories:**

1. Cardboard
2. Glass
3. Metal
4. Paper
5. Plastic
6. Trash

## 5. Web Application Framework

**Streamlit**

Streamlit is used to develop the interactive web application.

Its responsibilities include:

- Providing the user interface.
- Supporting image uploads.
- Displaying AI classification results.
- Showing confidence scores.
- Presenting recycling recommendations.
- Displaying analytics and classification history.

## 6. Image Processing

**Pillow and NumPy**

These libraries are used for image processing and numerical operations.

Their responsibilities include:

- Reading uploaded images.
- Converting images into RGB format.
- Resizing images to the required dimensions.
- Converting images into numerical arrays.
- Preparing image input for the AI model.

## 7. Data Analysis

**Pandas**

Pandas is used to organize, process and analyse classification records retrieved from the database.

## 8. Data Visualization

**Plotly and Matplotlib**

These libraries support graphical representation of project results.

They are used for:

- Waste category distribution.
- Classification statistics.
- Analytics visualizations.
- Confusion matrix generation.

## 9. Model Evaluation

**Scikit-learn**

Scikit-learn is used to evaluate the classification model through:

- Accuracy.
- Precision.
- Recall.
- F1-score.
- Confusion matrix.

## 10. Database Management

**SQLite**

SQLite provides persistent storage for classification information.

The database stores:

- Classification ID.
- Predicted waste category.
- Confidence score.
- Timestamp.

## 11. Development Environment

The project was developed using:

- Visual Studio Code.
- macOS.
- Python virtual environment.
- Terminal.
- Git and GitHub for version control and source code hosting.

## 12. Dataset

**Garbage Classification Dataset**

The project uses a garbage classification image dataset for training and evaluating the AI model.

**Dataset Information:**

| Parameter | Details |
|---|---|
| Total Images | 2,527 |
| Number of Categories | 6 |
| Categories | Cardboard, Glass, Metal, Paper, Plastic and Trash |
| Training Images | 2,022 |
| Validation Images | 505 |

**Dataset Source:**

https://www.kaggle.com/datasets/asdasdasasdas/garbage-classification

## 13. Conclusion

The selected technology stack provides the necessary tools to develop an AI-based waste classification system.

The integration of MobileNetV2, TensorFlow, Streamlit and SQLite enables EcoSort AI to perform image-based waste classification, provide recycling recommendations and maintain classification records through an interactive application.

---

**EcoSort AI — Technology for Sustainable Waste Management.**