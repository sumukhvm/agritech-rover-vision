import tensorflow as tf
import cv2
import numpy as np

# Load TFLite model and allocate tensors.
interpreter = tf.lite.Interpreter(model_path=r"C:\Users\USERNAME\Downloads\new_yolov5\last-fp16.tflite")
interpreter.allocate_tensors()

# Get input and output tensors.
input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()

# Load image and preprocess
img = cv2.imread(r"C:\Users\USERNAME\Downloads\imgvir.jpg")
img = cv2.resize(img, (256, 256))

# Convert the image to float32 and normalize
img = img.astype('float32')
img = img / 255.0

img = np.expand_dims(img, axis=0)

# Set the value of the input tensor
interpreter.set_tensor(input_details[0]['index'], img)

# Run inference
interpreter.invoke()

# Get the value of the output tensor
output_data = interpreter.get_tensor(output_details[0]['index'])

# Print the output data and its shape
print('Output data:', output_data)
print('Output shape:', output_data.shape)

# Define the classes
classes = ['Tomato___Bacterial_spot', 'Tomato___Early_blight','Tomato___healthy', 'Tomato___Late_blight', 'Tomato___Leaf_Mold', 'Tomato___Septoria_leaf_spot', 'Tomato___Spider_mites Two-spotted_spider_mite', 'Tomato___Target_Spot', 'Tomato___Tomato_mosaic_virus', 'Tomato___Tomato_Yellow_Leaf_Curl_Virus']

# Check if the output is within the range of classes
if np.argmax(output_data) < len(classes):
    print('Detected class: ', classes[np.argmax(output_data)])
else:
    print('The model output is out of range of the classes list.')
