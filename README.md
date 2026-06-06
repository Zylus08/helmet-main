# Helmet Detection System using YOLO

## Overview
This project implements a real-time helmet detection system using deep learning and computer vision techniques. The system identifies whether a motorcyclist is wearing a helmet from images or video streams, helping improve road safety enforcement through automation.

It is built using the YOLO (You Only Look Once) object detection framework and optimized for deployment on edge devices like Jetson Nano.

---

## Objectives
- Detect helmet vs no-helmet in real-time
- Build and train a custom dataset
- Achieve high accuracy with low latency
- Deploy on resource-constrained devices
- Improve detection for small objects

---

## Problem Statement
Manual helmet monitoring is inefficient, error-prone, and not scalable.

This project solves that by creating an automated AI-based detection system that works in real-world conditions such as lighting variations, occlusion, and traffic density.

---

## Methodology
1. Dataset Creation  
   - Extracted frames from traffic videos  
   - Annotated images using bounding boxes  

2. Preprocessing  
   - Image resizing  
   - Data augmentation (flipping, scaling)  

3. Model Training  
   - Used YOLOv5  
   - Tuned hyperparameters  
   - Monitored training loss and metrics  

4. Evaluation Metrics  
   - Precision  
   - Recall  
   - Mean Average Precision (mAP)  

---

## System Architecture

Input Video
↓
Frame Extraction
↓
Preprocessing
↓
YOLO Model
↓
Detection (Helmet / No Helmet)
↓
Output with Bounding Boxes & Confidence Scores


---

## Tech Stack
- Language: Python  
- Framework: YOLOv5  
- Library: PyTorch  
- Tools: OpenCV, LabelImg  
- Hardware: GPU, Jetson Nano  

---

## Implementation
- Trained YOLOv5 model on a custom dataset  
- Tested on images and video streams  
- Deployed on Jetson Nano with optimizations  

---

## Results
- Achieved good performance in normal conditions  
- Real-time detection was successful  

Limitations:
- Difficulty detecting small helmets  
- Reduced performance with occlusion  
- Some false positives  

---

## YOLOv5 vs YOLOv8 (Project Context)

| Feature                  | YOLOv5                          | YOLOv8                          |
|--------------------------|----------------------------------|----------------------------------|
| Architecture             | CNN-based                       | CNN + Anchor-free design        |
| Performance              | Stable and reliable             | Higher accuracy overall         |
| Speed                    | Fast                            | Slightly faster                 |
| Ease of Use              | Mature but setup-heavy          | More user-friendly              |
| Training Pipeline        | Manual configuration required   | Simplified training pipeline    |
| Small Object Detection   | Moderate                        | Improved detection              |
| Deployment (Jetson Nano) | Well-supported                  | Limited support / needs tuning  |
| Community Support        | Very strong                     | Growing rapidly                 |
| Flexibility              | Less flexible                   | More flexible and modular       |
| Suitability(This Project)| Best for edge deployment        | Better for accuracy experiments |


---

## Use Cases
- Traffic law enforcement  
- Smart city surveillance  
- CCTV monitoring  
- Highways and intersections  
- Industrial safety monitoring  
- Insurance verification  

---

## Challenges Faced
- Detecting small helmets  
- Dataset imbalance  
- Jetson Nano hardware limitations  
- Real-time optimization  
- Occlusion and motion blur  

---

## Future Scope
- Use YOLOv8 or transformer-based models  
- Improve dataset diversity  
- Integrate number plate recognition  
- Cloud deployment for scalability  
- TensorRT optimization  
- Mobile monitoring application  
- Automated alert system  
- Multi-camera tracking  

---
