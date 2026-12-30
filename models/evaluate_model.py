
import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

# Configuration
DATA_DIR = Path("data/waste_dataset")
MODEL_PATH = "models/waste_classifier.keras"

IMG_SIZE = (224, 224)
BATCH_SIZE = 16
SEED = 42

# Load validation dataset
val_ds = tf.keras.utils.image_dataset_from_directory(
    DATA_DIR,
    validation_split=0.2,
    subset="validation",
    seed=SEED,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=True
)

class_names = val_ds.class_names

print("\nWaste Categories:", class_names)

# Load trained model
model = tf.keras.models.load_model(MODEL_PATH)

print("\nModel loaded successfully!")

# Collect actual labels and predictions
y_true = []
y_pred = []

for images, labels in val_ds:
    predictions = model.predict(images, verbose=0)

    predicted_classes = np.argmax(
        predictions,
        axis=1
    )

    y_true.extend(labels.numpy())
    y_pred.extend(predicted_classes)

# Calculate accuracy
accuracy = accuracy_score(y_true, y_pred)

print("\n===================================")
print("       MODEL EVALUATION RESULTS")
print("===================================")

print(f"\nValidation Accuracy: {accuracy * 100:.2f}%")

# Classification report
print("\nClassification Report:\n")

print(
    classification_report(
        y_true,
        y_pred,
        labels=list(range(len(class_names))),
        target_names=class_names,
        zero_division=0
    )
)

# Confusion matrix
cm = confusion_matrix(
    y_true,
    y_pred,
    labels=list(range(len(class_names)))
)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=class_names
)

display.plot(
    cmap="Blues",
    xticks_rotation=45
)

plt.title("EcoSort AI - Confusion Matrix")
plt.tight_layout()

# Save evaluation graph
Path("results").mkdir(exist_ok=True)

plt.savefig(
    "results/confusion_matrix.png",
    dpi=300,
    bbox_inches="tight"
)

print("\nConfusion matrix saved to:")
print("results/confusion_matrix.png")

plt.show()

print("\nModel evaluation completed!")
