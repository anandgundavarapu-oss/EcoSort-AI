import numpy as np
import tensorflow as tf

WASTE_CATEGORIES = [
    "cardboard",
    "glass",
    "metal",
    "paper",
    "plastic",
    "trash"
]

def preprocess_image(image):
    image = image.convert("RGB")
    image = image.resize((224, 224))

    image_array = np.array(
        image,
        dtype=np.float32
    )

    return np.expand_dims(image_array, axis=0)


def classify_waste(image, model):
    processed_image = preprocess_image(image)

    predictions = model.predict(
        processed_image,
        verbose=0
    )

    predicted_index = int(
        np.argmax(predictions[0])
    )

    confidence = float(
        predictions[0][predicted_index]
    )

    return {
        "category": WASTE_CATEGORIES[predicted_index],
        "confidence": confidence * 100
    }