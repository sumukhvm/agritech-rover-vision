import cv2
import numpy as np
import tensorflow as tf

# Load the TensorFlow Lite model
interpreter = tf.lite.Interpreter(model_path=r"C:\Users\USERNAME\Downloads\new_yolov5\last-fp16.tflite")
interpreter.allocate_tensors()

# Get input and output details
input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()

# Load and preprocess the input image
image_path = r"C:\Users\USERNAME\Downloads\imgvir.jpg"
image = cv2.imread(image_path)
original_image = image.copy()
image = cv2.resize(image, (input_details[0]['shape'][2], input_details[0]['shape'][1]))
image = image / 255.0
image = np.expand_dims(image, axis=0).astype(input_details[0]['dtype'])

# Set the input tensor
interpreter.set_tensor(input_details[0]['index'], image)

# Run inference
interpreter.invoke()

# Get the output tensor
output = interpreter.get_tensor(output_details[0]['index'])

# Post-process the output
# This example assumes YOLOv5 output format [batch, grid, grid, anchors, [x, y, w, h, class]]
# You may need to adjust based on your YOLOv5 model's output format

# Reshape and concatenate the bounding box information
boxes = np.reshape(output, (-1, 4 + 1))

# Apply non-maximum suppression (NMS)
# You may need to adjust parameters like score threshold and IoU threshold based on your model
boxes = cv2.dnn.NMSBoxes(boxes[:, :4], boxes[:, 4], score_threshold=0.5, nms_threshold=0.4)

# Display bounding boxes on the original image
# Display bounding boxes on the original image
for i in range(len(boxes)):
    box = boxes[i]
    confidence = output[0, box[0], box[1], box[2], 4]  # Assuming 0 is the batch dimension
    if confidence > 0.5:
        box = [int(val) for val in box]
        cv2.rectangle(original_image, (box[0], box[1]), (box[2], box[3]), (0, 255, 0), 2)
        cv2.putText(original_image, f'Confidence: {confidence:.2f}', (box[0], box[1] - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)



# Display the result
cv2.imshow('Object Detection', original_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
