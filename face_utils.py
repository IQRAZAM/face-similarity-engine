import numpy as np
from deepface import DeepFace


def extract_embedding(image_path, model_name="ArcFace"):
    """
    Extract face embedding from an image.
    Raises Exception if no face is detected.
    """
    result = DeepFace.represent(
        img_path=image_path,
        model_name=model_name,
        enforce_detection=True,
        align=True
    )

    return np.array(result[0]["embedding"])


def cosine_similarity(vec1, vec2):
    """
    Compute cosine similarity between two vectors
    """
    return float(
        np.dot(vec1, vec2) /
        (np.linalg.norm(vec1) * np.linalg.norm(vec2))
    )
