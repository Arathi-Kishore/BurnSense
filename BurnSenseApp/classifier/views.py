from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np
import os

# Load your trained model
model_path = os.path.join(os.path.dirname(__file__), 'burn_model.h5')
model = tf.keras.models.load_model(model_path)

def index(request):
    if request.method == 'POST' and request.FILES['image']:
        # 1. Save the uploaded image
        file = request.FILES['image']
        fs = FileSystemStorage()
        filename = fs.save(file.name, file)
        file_url = fs.url(filename)
        img_path = fs.path(filename)

        # 2. Prepare the image for the AI
        img = image.load_img(img_path, target_size=(224, 224))
        img_array = image.img_to_array(img) / 255.0
        img_array = np.expand_dims(img_array, axis=0)

        # 3. Make Prediction
        predictions = model.predict(img_array)
        class_idx = np.argmax(predictions[0])
        
        # Mapping results
        classes = ['First Degree (Superficial)', 'Second Degree (Partial-Thickness)', 'Third Degree (Full-Thickness)']
        result = classes[class_idx]

        return render(request, 'index.html', {'result': result, 'image_url': file_url})

    return render(request, 'index.html')