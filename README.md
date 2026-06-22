# Edge AI Predictive Maintenance (AIEC CEP)

This project features a custom, low-power Convolutional Neural Network (CNN) designed to predict machine failures directly on edge devices.

## Features
- **Custom CNN Architecture:** Designed specifically for predictive maintenance using sensor data.
- **Edge Deployment Optimization:** The model is optimized using INT8 post-training quantization, which drastically minimizes RAM usage to sub-KB scales, allowing it to run on microcontrollers and low-power IoT devices.
- **Data Processing:** Includes pipelines for extracting, processing, and handling complex `.mat` datasets to train the neural network.

## Tech Stack
- **Language:** Python
- **Machine Learning:** TensorFlow / Keras
- **Edge AI:** Edge Impulse, INT8 Quantization
