from ml.image_model.predict import predict_image
import os
import shutil
import uuid

UPLOAD_DIR = "uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

async def check_image(file):
    # Save file temporarily
    file_id = str(uuid.uuid4())
    extension = os.path.splitext(file.filename)[1]
    file_path = os.path.join(UPLOAD_DIR, f"{file_id}{extension}")
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Simple validation
    try:
        from PIL import Image
        with Image.open(file_path) as img:
            pass # Check if it can be opened
    except Exception:
        if os.path.exists(file_path): os.remove(file_path)
        return {"error": "Invalid or corrupted image format"}
    
    result = predict_image(file_path)
    
    # Cleanup (keep for a bit if needed for display, but here we cleanup)
    # Actually, let's keep it in uploads and cleanup periodically or just leave it for now
    
    return result
