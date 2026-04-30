import os
import numpy as np
from PIL import Image
from .utils import get_ela_score

def predict_image(image_path: str):
    if not os.path.exists(image_path):
        return {"error": "Image file not found"}

    try:
        score = get_ela_score(image_path)
        
        # Threshold for ELA score (based on common forensic benchmarks)
        # Typically, a score > 2.0 is highly suspicious for a standard JPEG
        threshold = 2.0
        
        is_tampered = score > threshold
        confidence = min(0.99, 0.5 + (score / 10.0))
        
        return {
            "prediction": "Tampered" if is_tampered else "Genuine",
            "confidence": round(float(confidence), 4),
            "ela_score": round(float(score), 4)
        }
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    # Test with a dummy if needed
    pass
