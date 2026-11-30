# Edge-Enabled Multimodal Sensor Fusion for Real-Time Inpatient Risk and Privacy-Preserving Fall Detection

An edge-enabled multimodal patient risk detection framework designed for hospital inpatient and psychiatric ward safety. The system integrates wearable physiological telemetry, contactless 60-64 GHz millimeter-wave (mmWave) radar point clouds, permitted IP CCTV streams, and Bluetooth Low Energy (BLE) localization beacons to detect unassisted falls, acute physiological distress, and sustained gaze fixation while preserving visual privacy in restricted zones such as restrooms.

## Team & Mentor
* **DEVA ABISHEK P** (`devaabishek9@gmail.com`)
* **Aravind Kumar Sasikumar Samundi** (`aravindsasi72020@gmail.com`)
* **SURYA R** (`suryarajendran0713@gmail.com`)
* **Advisor:** Dr. Kumaran U, Dept. of Computer Science and Engineering (IoT), Saveetha Engineering College, Chennai, India

## System Overview
* **Sensing & Localization:** Wearable PPG/accelerometer smartband, 60-64 GHz 3Tx/4Rx mmWave radar (120 deg FOV), 2MP 1080p 30fps IP CCTV in permitted zones, and BLE room beacons.
* **AI & Risk Fusion:** VideoMAE for spatiotemporal action anomaly recognition, DirectMHP for full-range 3D head-pose gaze fixation tracking, unsupervised LSTM-AutoEncoder for reconstruction-error physiological anomaly scoring, and weighted multimodal risk fusion.
* **Edge & Alerting Stack:** Intel Xeon Gold 6426, 256 GB RAM, 4x NVIDIA RTX A5000 GPUs, Ubuntu 22.04, Python, PyTorch, NVIDIA Triton Inference Server, `paho-mqtt`, FastAPI, WebSockets, React, and PostgreSQL with TLS 1.3 and AES-256.

## Evaluation Summary (Review 2)
* **Multimodal Fusion:** 95.4% accuracy, 94.8% precision, 96.1% recall, 95.4% F1-score, and 1.42 s average end-to-end alert latency.
* **Standalone Baselines:** Wearable Only (88.2% accuracy), CCTV Only (86.5% accuracy), Radar Only (84.0% accuracy).

## Note
This prototype supports clinical decision support and is not a certified medical diagnostic device.
