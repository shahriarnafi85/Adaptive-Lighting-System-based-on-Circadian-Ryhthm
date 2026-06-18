# Design and Implementation of an Adaptive Lighting System Based on Circadian Rhythm

## Project Overview
This project presents an end-to-end, edge-computed Human Centric Lighting (HCL) platform that dynamically tunes indoor lighting spectral parameters based on real-time environmental metrics and user physiology. The system optimizes localized indoor spaces to mitigate circadian disruption, achieving a verified 64% reduction in daily energy utilization compared to static installations.

## Core Architectural Layers
* **Wearable Sensor Hub (ESP32):** Streams heart rate, blood oxygen saturation (SpO2), and body temperature over local WiFi TCP/IP (Port 8766) via shared I2C configurations.
* **Central Processing & Automation Core (Raspberry Pi 5):** Collects UART/I2C streams, initializes local SQLite data logging pipelines, and evaluates 45-feature input profiles.
* **Edge AI Engine (TensorFlow Lite):** Runs localized deep neural network inferences at the edge in < 50ms, predicting optimal [R, G, B, W] PWM profiles for a 160-element WS2812B array (1900K - 6500K).
* **Monitoring Environment:** Concurrently processes a responsive web-based Flask control matrix allowing real-time telemetry overrides without data escaping to public cloud services.

## Software, Solvers & Modeling Toolchain
* **MATLAB Simulink:** Run via variable-step ODE45 solvers to evaluate mathematical melatonin suppression characteristics mapped alongside baseline Hill Equations.
* **Google Colab (Python 3.11):** Employed for deep dense layer compilation, feature engineering optimization, and custom MinMaxScaler formatting layers.
* **Altium Designer:** Utilized to standardize functional schematic documentation, power rail decoupling topologies, and hardware node interfaces.

## Hardware Specifications
* Central Controller: Raspberry Pi 5 (8GB RAM, BCM2712 Architecture)
* Local Biosensors: MAX30100 (Pulse Oximeter), MAX30205 (Medical-grade Thermal Sensor)
* Environmental/Presence Nodes: AS7341 Spectral Detector, HLK-LD2410C 24GHz mmWave Radar
* Actuator Drivers: L298N Dual H-Bridge Platform (DC Fan Climate Matrix)
