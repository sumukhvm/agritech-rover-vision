import torch
from pathlib import Path
from PIL import Image
from matplotlib import pyplot as plt

# Define the path to your custom YOLOv5 weights file
weights_path = r"D:\IIIT-B\Agritech Project\new_yolov5\last.pt"


# Load the custom YOLOv5 model
model = torch.hub.load(r"D:\IIIT-B\Agritech Project\yolov5-master\yolov5-master", 'custom', path=weights_path, source='local', force_reload=True)

# Load an image from URL or local file
img_path = r"C:\Users\USERNAME\Downloads\imgvir.jpg"
img = Image.open(img_path)



# Perform inference
results = model(img)

# Display the results
results.show()

# Save the results
results.save(Path('output'))

# Display the image with matplotlib
plt.imshow(results.render()[0])
plt.show()
