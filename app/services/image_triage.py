from fastapi import UploadFile
from PIL import Image
import io
import numpy as np
from app.api.schemas import ImageTriageResponse

LABELS = ["pothole","garbage","tree_fall","other"]

async def run(file: UploadFile) -> ImageTriageResponse:
    img_bytes = await file.read()
    img = Image.open(io.BytesIO(img_bytes)).convert("RGB").resize((64,64))
    arr = np.array(img)
    # Tiny heuristic: brown/gray dominance -> pothole; green dominance -> tree_fall;
    # else garbage/other.
    means = arr.mean(axis=(0,1))  # R,G,B
    r,g,b = means
    if (r+g+b)/3 < 90: label = "pothole"
    elif g > r and g > b: label = "tree_fall"
    else: label = "garbage"
    conf = 0.55
    because = f"Color heuristic R:{r:.1f} G:{g:.1f} B:{b:.1f}"
    if label not in LABELS: label="other"
    return ImageTriageResponse(label=label, confidence=conf, because=because)
