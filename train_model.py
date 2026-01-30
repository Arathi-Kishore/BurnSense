import tensorflow as tf
from tensorflow.keras.applications import VGG16
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Flatten, Dropout
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# 1. Configuration
img_size = (224, 224)
batch_size = 32
epochs = 20 # Start small, you can increase this later

# 2. Data Augmentation (Increases your dataset size by flipping/rotating images)
datagen = ImageDataGenerator(
    rescale=1./255,          # Normalize pixel values (0-255 to 0-1)
    validation_split=0.2,    # 20% of data for testing, 80% for training
    rotation_range=20,
    horizontal_flip=True,
    zoom_range=0.2
)

train_data = datagen.flow_from_directory(
    'dataset',
    target_size=img_size,
    batch_size=batch_size,
    class_mode='categorical',
    subset='training'
)

val_data = datagen.flow_from_directory(
    'dataset',
    target_size=img_size,
    batch_size=batch_size,
    class_mode='categorical',
    subset='validation'
)

# 3. Build Model (Transfer Learning)
vgg_base = VGG16(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
vgg_base.trainable = False # Freeze the VGG16 weights

model = Sequential([
    vgg_base,
    Flatten(),
    Dense(256, activation='relu'),
    Dropout(0.5), # Prevents the model from "memorizing" images (overfitting)
    Dense(3, activation='softmax') # 3 units for our 3 degrees of burns
])

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

# 4. Start Training
print("Training started...")
history = model.fit(train_data, validation_data=val_data, epochs=epochs)

# 5. Save the Model (Crucial for Django later)
model.save('burn_model.h5')
print("Model saved as burn_model.h5")