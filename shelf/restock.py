
"""Part B: turn the detections into a restock list the store team can act on."""
from __future__ import annotations


def restock(detections_by_image: dict[str, list[dict]], planogram: dict[str, dict]) -> list[str]:
    """Convert detected gaps into an ordered restock list."""

    result = []

    # Process photos in planogram order
    for image_name, photo_plan in planogram.items():
        detections = detections_by_image.get(image_name, [])

        # Keep only confident gap detections
        gaps = [
            detection
            for detection in detections
            if detection.get("label") == "gap"
            and detection.get("score", 0) >= 0.5
        ]

        # Process shelves from top to bottom
        shelves = sorted(photo_plan["shelves"], key=lambda s: s["shelf"])

        for shelf in shelves:
            shelf_number = shelf["shelf"]
            location = photo_plan["location"]

            # Count gaps belonging to each section
            sections = sorted(shelf["sections"], key=lambda s: s["x1"])

            for section in sections:
                count = 0

                for detection in gaps:
                    x1, y1, x2, y2 = detection["box"]

                    center_x = (x1 + x2) / 2
                    center_y = (y1 + y2) / 2

                    # Check whether the gap belongs to this shelf
                    in_shelf = shelf["y1"] <= center_y < shelf["y2"]

                    # Check whether the gap belongs to this section
                    in_section = section["x1"] <= center_x < section["x2"]

                    if in_shelf and in_section:
                        count += 1

                if count > 0:
                    product = section["product"]
                    gap_word = "gap" if count == 1 else "gaps"

                    result.append(
                        f"{location}, shelf {shelf_number}: "
                        f"{count} {gap_word}, restock {product}"
                    )

    return result
