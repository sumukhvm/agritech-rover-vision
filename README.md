# Agritech Rover Vision System

The rover project aimed to recognise plant leaf conditions from a camera during autonomous operation. My contribution covered the vision system, including preparing labelled images, training YOLO models, exporting them to TensorFlow Lite and working on integration with the existing rover hardware.

The models cover healthy and diseased leaves across apple, corn, grape and tomato. The tomato dataset also includes a spider-mite infestation class.

## Project files

| Folder | Contents |
| --- | --- |
| [Dataset configuration](datasets) | YOLO class definitions and the batch annotation script |
| [YOLOv5 experiments](experiments/yolov5) | Crop-specific training configurations, metric logs and plots |
| [YOLOv8 tomato experiment](experiments/yolov8/tomato-four-class) | Four-class training configuration, validation plots and results |
| [Inference prototypes](deployment/prototypes) | Python experiments for reading images, running inference and displaying predictions |

The local project also contains labelled image datasets, trained YOLO weights, FP16 TensorFlow Lite exports, the tomato C header and the original archive.

The saved scripts and configs reflect the original Windows and Colab environments. Some still point to their original paths.

## Intended onboard deployment

The two candidate boards were a Raspberry Pi and an Arduino Portenta H7. The local project files contain an FP16 TensorFlow Lite export and a C header for the tomato model. They do not establish which board was used for inference or record an on-device run. The tomato model file is about 40 MiB, so memory requirements and runtime compatibility are part of evaluating whether that export can run on the chosen board.

## Recorded results

| Model | Classes | Training epochs | Final validation mAP@0.5 | Final validation mAP@0.5–0.95 |
| --- | ---: | ---: | ---: | ---: |
| [YOLOv5m, apple](experiments/yolov5/apple/results.csv) | 4 | 100 | 99.50% | 89.55% |
| [YOLOv5m, corn](experiments/yolov5/corn/results.csv) | 4 | 100 | 99.09% | 89.02% |
| [YOLOv5m, grape](experiments/yolov5/grape/results.csv) | 4 | 100 | 99.50% | 91.66% |
| [YOLOv5m, tomato](experiments/yolov5/tomato/results.csv) | 10 | 50 | 99.49% | 98.29% |
| [YOLOv8m, tomato](experiments/yolov8/tomato-four-class/runs/detect/train/results.csv) | 4 | 5 | 99.31% | 99.27% |

The saved validation annotations each use one bounding box covering almost the entire image. The metrics describe performance on that annotation setup and do not establish that the models can locate symptoms within a leaf. Exact image duplicates were also found across the saved training and validation splits for apple and both tomato experiments.

[YOLOv8 validation confusion matrix](experiments/yolov8/tomato-four-class/runs/detect/train/confusion_matrix_normalized.png)

## What would complete the project record

1. **Rover demonstration.** Add a short clip showing the camera feed, the prediction and the rover operating together. A labelled photo would also show where the camera and controller sat.
2. **Deployment details.** If inference ran onboard, record which board and camera were used, which model ran, and how predictions were displayed or passed to the rover software. Include the original integration code if available.
3. **On-device and field results.** Add measured latency or frame rate and examples from the rover camera, including mistakes. An independently collected set without training duplicates would make the field results easier to assess.
4. **Dataset credits.** Record where the images came from and their licences before sharing the project publicly.
