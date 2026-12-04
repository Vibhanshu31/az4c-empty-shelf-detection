
"""Part A: find the packs and the gaps in one shelf photo."""
from __future__ import annotations

from pathlib import Path
from ultralytics import YOLO

CLASSES = ["Biscuits", "Cereal", "Juice", "Soap", "Noodles", "Tea", "gap"]

MODEL_PATH = Path(__file__).resolve().parent / "weights" / "best.pt"

_model = None


def detect(image_path: str | Path) -> list[dict]:
    """Detect every pack and gap in one shelf photo.

    Returns dictionaries containing label, pixel bounding box and confidence.
    """
    global _model

    image_path = Path(image_path)

    if not image_path.is_file():
        raise FileNotFoundError(f"Image not found: {image_path}")

    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            f"Model weights not found: {MODEL_PATH}. "
            "Copy best.pt into shelf/weights/."
        )

    # Load the model only once, not for every image.
    if _model is None:
        _model = YOLO(str(MODEL_PATH))

    results = _model.predict(
        source=str(image_path),
        conf=0.001,
        device="cpu",
        max_det=1000,
        verbose=False,
    )

    detections = []

    for result in results:
        if result.boxes is None:
            continue

        for box in result.boxes:
            class_id = int(box.cls[0].item())

            if class_id < 0 or class_id >= len(CLASSES):
                continue

            x1, y1, x2, y2 = box.xyxy[0].tolist()
            score = float(box.conf[0].item())

            detections.append({
                "label": CLASSES[class_id],
                "box": [
                    float(x1),
                    float(y1),
                    float(x2),
                    float(y2),
                ],
                "score": score,
            })

    return detections
