from PIL import Image, ImageChops, ImageEnhance
import os

def perform_ela(image_path, quality=90):
    """Performs Error Level Analysis on an image."""
    temp_filename = os.path.join(os.path.dirname(image_path), 'temp_ela.jpg')
    
    original = Image.open(image_path).convert('RGB')
    original.save(temp_filename, 'JPEG', quality=quality)
    
    temporary = Image.open(temp_filename)
    
    # Calculate the difference
    ela_image = ImageChops.difference(original, temporary)
    
    # Get extremas to find the scale factor
    extrema = ela_image.getextrema()
    max_diff = max([ex[1] for ex in extrema])
    if max_diff == 0:
        max_diff = 1
    scale = 255.0 / max_diff
    
    # Enhance the difference
    ela_image = ImageEnhance.Brightness(ela_image).enhance(scale)
    
    # Cleanup
    if os.path.exists(temp_filename):
        os.remove(temp_filename)
        
    return ela_image

def get_ela_score(image_path):
    """Returns a simple score based on ELA (higher means more suspicious)."""
    ela_img = perform_ela(image_path)
    # Simple heuristic: average brightness of the ELA image
    stat = ela_img.getdata()
    avg = sum([sum(p) for p in stat]) / (len(stat) * 3)
    return avg
