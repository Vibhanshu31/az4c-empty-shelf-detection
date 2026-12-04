# Research: Empty Shelf Detection

## 1. The question

Which approach can detect products and empty gaps in Nimbus Mart shelf photos?

## 2. What I compared

| | Option A: Classical computer vision | Option B: YOLOv8n |
|---|---|---|
| How it works | Uses image processing, colours, edges and shapes to find empty spaces. | Uses a trained deep-learning model to detect products and gaps with bounding boxes. |
| Where it ran | Not implemented or benchmarked. | Local Windows laptop, Intel i5-10200H CPU. |
| Images used to train or tune | Not applicable. | 250 training images. |
| Images kept aside to check | Not measured. | 50 validation images. |
| Time to train or tune | Not measured. | 50 epochs; exact time not recorded. |
| mAP@0.5 | Not measured. | 0.998 |
| Gap count right, per shelf (%) | Not measured. | Not measured separately. |
| Time per photo | Not measured. | Not measured separately. |
| Licence | Depends on implementation and libraries. | AGPL-3.0. |

## 3. What I chose and why

I chose YOLOv8n because it detects multiple product categories and empty gaps in the same image. It learns visual features from labelled examples instead of relying only on fixed colour or edge rules. Its validation mAP@0.5 was 0.998, and the trained weights are approximately 6.2 MB, below the 50 MB limit. It runs locally on CPU after setup.

## 4. mAP in my own words

IoU (Intersection over Union) measures how much a predicted bounding box overlaps the correct labelled box. An IoU of 0.5 means the overlap must be at least 50% for a detection to count as a match. Precision measures how many predicted detections were correct, while recall measures how many real objects were found. Average Precision combines precision and recall across confidence thresholds, and mAP averages this score across classes.

## 5. One number that shows it works

YOLOv8n achieved mAP@0.5 of 0.998 on 50 validation images kept separate from the 250 training images. Overall validation precision was 0.994 and recall was 0.989. The stricter mAP@0.5:0.95 score was 0.975. These results are from generated validation images and do not guarantee the same performance on real store photos.

## 6. What would change on real store photos

Generated images are more controlled than real supermarket photographs. Real shelves may have different lighting, reflections, occlusions, tilted products, packaging designs and camera angles. I would collect and label real store photographs, include difficult conditions in the training data, and retrain and validate the model. I would also measure per-shelf restock accuracy and inference time on a larger real-world test set.

## 7. Sources

- Ultralytics YOLO documentation: https://docs.ultralytics.com/
- Model evaluation: https://docs.ultralytics.com/guides/model-evaluation-insights/
- Ultralytics licence: https://www.ultralytics.com/license
- YOLOv8 repository: https://github.com/ultralytics/ultralytics
