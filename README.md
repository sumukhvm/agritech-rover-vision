# Agritech Rover Vision System

Camera-based crop health monitoring for an autonomous land rover. I developed the **vision system** for the existing rover hardware, from preparing leaf-image datasets and fine-tuning YOLO models to exporting them for onboard inference experiments.

## My contribution

- Organised labelled images for **apple, corn, grape and tomato**, including healthy leaves and conditions such as rust, blight and spider-mite damage.
- Fine-tuned four crop-specific **YOLOv5m** models and ran a separate four-class **YOLOv8m** tomato experiment.
- Exported the crop models to **FP16 TensorFlow Lite**, packaged the tomato model as a C byte array, and prototyped camera input, image preprocessing and prediction display in Python.

## Validation results

The five logged runs used separate training and validation folders. The table reports the **final logged epoch** for each experiment.

| Model | Crop | Classes | Epochs | mAP@0.5 | mAP@0.5–0.95 |
| --- | --- | ---: | ---: | ---: | ---: |
| [YOLOv5m](experiments/yolov5/apple/results.csv) | Apple | 4 | 100 | 99.50% | 89.55% |
| [YOLOv5m](experiments/yolov5/corn/results.csv) | Corn | 4 | 100 | 99.09% | 89.02% |
| [YOLOv5m](experiments/yolov5/grape/results.csv) | Grape | 4 | 100 | 99.50% | 91.66% |
| [YOLOv5m](experiments/yolov5/tomato/results.csv) | Tomato | 10 | 50 | 99.49% | 98.29% |
| [YOLOv8m](experiments/yolov8/tomato-four-class/runs/detect/train/results.csv) | Tomato | 4 | 5 | 99.31% | 99.27% |

Each validation image uses a single bounding box that covers nearly the whole frame. The scores reflect **image-level condition recognition with a full-frame box**. Symptom localisation and field performance were outside this evaluation. A later audit found exact image matches across the saved training and validation splits for apple and both tomato experiments.

<img src="experiments/yolov8/tomato-four-class/runs/detect/train/confusion_matrix_normalized.png" alt="Normalised confusion matrix for the four-class YOLOv8 tomato validation run" width="640">

*Four-class tomato validation run covering bacterial spot, early blight, late blight and healthy leaves.*

## Rover deployment

I explored **Raspberry Pi** and **Arduino Portenta H7** as candidate onboard platforms. The tomato FP16 export is about 40 MiB, and the project includes a C header with the model bytes. The saved artifacts document export and host-side inference experiments. The final onboard target and inference speed are unverified.

## Repository guide

| Folder | Contents |
| --- | --- |
| [Dataset configuration](datasets) | Crop class definitions and batch annotation script |
| [Experiments](experiments) | Training configurations, validation logs and plots |
| [Inference prototypes](deployment/prototypes) | Python experiments for input preprocessing and prediction display |

The prototypes retain paths from the original development environment. Raw images, model binaries and the original archive are stored locally.
