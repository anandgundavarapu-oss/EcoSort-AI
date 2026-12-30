
import numpy as np
from PIL import Image

IMAGE_SIZE = (224, 224)

def prepare_image(image):
    """
    Prepare an uploaded image for AI classification.
    """

    if not isinstance(image, Image.Image):
        image = Image.open(image)

    image = image.convert("RGB")
    image = image.resize(IMAGE_SIZE)

    image_array = np.array(
        image,
        dtype=np.float32
    )

    image_array = image_array / 255.0

    return np.expand_dims(image_array, axis=0)
