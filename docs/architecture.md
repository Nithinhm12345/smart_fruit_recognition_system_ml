# System Architecture

## 1. Overview

The system contains two major workflows.

A. Model Development
B. Live Image Recognition

## 2. Model Development

Dataset Collection
       |
Image Cleaning
       |
Image Labelling
       |
Dataset Splitting
       |
Image Preprocessing
       |
CNN Model Training
       |
Model Evaluation
       |
Model Export

## 3. Live Image Recognition

User
 |
Webcam
 |
Image Capture
 |
Streamlit Application
 |
Image Preprocessing
 |
Trained Model
 |
Fresh / Rotten Prediction
 |
Result Display
 |
Prediction History

## 4. Deployment Architecture

Training Environment:
Developer Laptop

Inference Environment:
Streamlit Community Cloud

Source Code:
GitHub

## 5. Future Enhancements

1. Fruit type identification
2. Automatic image capture
3. Hardware integration
4. Prediction analytics dashboard
5. Persistent prediction history