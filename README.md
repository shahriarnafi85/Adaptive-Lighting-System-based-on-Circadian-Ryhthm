# Adaptive-Lighting-System-based-on-Circadian-Ryhthm

Tech Stack: Raspberry Pi, ESP32, Python, AS7341, MAX30100, HLK-LD2410C


Designed and developed an AI-driven adaptive lighting system that adjusts light intensity and correlated color temperature (1900K–6500K) based on physiological and environmental conditions to support human circadian rhythms.

Trained and deployed a TensorFlow Lite neural network using 45 physiological and environmental features, achieving 0.0174 MSE and real-time inference latency below 50 ms on edge hardware.

Integrated heart rate, SpO₂ and body temperature sensors through ESP32-Raspberry Pi communication over Wi-Fi, continuously feeding physiological data into the AI model to determine the optimal lighting condition for the user's biological state.

