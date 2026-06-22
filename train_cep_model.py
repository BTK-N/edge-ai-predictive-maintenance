import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
import numpy as np
import os

# 1. LOAD THE EXPORTED FEATURES
X_train = np.load('numpy data/ei-pmc-cep-57-spectral-features-X_training.7.npy')
y_train = np.load('numpy data/ei-pmc-cep-57-spectral-features-y_training.7.npy')

# 2. DEFINE ARCHITECTURE (Requirement: Dense(64) -> Dense(32) -> Dense(4))
model = Sequential([
    Dense(64, activation='relu', input_shape=(X_train.shape[1],)),
    Dropout(0.1),
    Dense(32, activation='relu'),
    Dense(4, activation='softmax')
])

model.compile(optimizer='adam', 
              loss='sparse_categorical_crossentropy', 
              metrics=['accuracy'])

# 3. TRAIN THE MODEL
print("Starting Custom Model Training (Task 6)...")
model.fit(X_train, y_train, epochs=30, batch_size=32, validation_split=0.2)

# 4. FULL INT8 QUANTIZATION (Requirement: Task 7)
def representative_data_gen():
    for i in range(100):
        # Use a small subset of training data for calibration
        data = np.expand_dims(X_train[i], axis=0).astype(np.float32)
        yield [data]

print("Converting to FULL INT8 Quantized TFLite (Task 7)...")
converter = tf.lite.TFLiteConverter.from_keras_model(model)
converter.optimizations = [tf.lite.Optimize.DEFAULT]
converter.representative_dataset = representative_data_gen
# Ensure that if any ops can't be quantized, the converter throws an error
converter.target_spec.supported_ops = [tf.lite.OpsSet.TFLITE_BUILTINS_INT8]
# Set the input and output tensors to uint8 or int8
converter.inference_input_type = tf.int8
converter.inference_output_type = tf.int8

tflite_model_quantized = converter.convert()

# 5. SAVE THE FINAL MODEL
with open('cep_model_quantized.tflite', 'wb') as f:
    f.write(tflite_model_quantized)

print("SUCCESS! Final model saved as 'cep_model_quantized.tflite'")
print(f"Model size: {os.path.getsize('cep_model_quantized.tflite') / 1024:.2f} KB")
