# Dataset Engineering Plan

## 1. Dataset Information

Name: Fresh and Rotten Fruits Dataset
Authors:
- Nusrat Sultana
- Musfika Jahan
- Mohammad Shorif Uddin

Publication Year: 2022

Source:
https://data.mendeley.com/datasets/bdd69gyhv8/1

DOI: 10.17632/bdd69gyhv8.1

License: CC BY 4.0

## 2. Dataset Details

Original Images: 3200
Fresh Images: 1600
Rotten Images: 1600

Fruit Categories:
1. Apple
2. Banana
3. Orange
4. Grape
5. Guava
6. Jujube
7. Pomegranate
8. Strawberry

## 3. Project Objective

Initial Classification:
- Fresh
- Rotten

Future Enhancement:
- Identify fruit type.
- Identify freshness.

## 4. Data Preparation Strategy

1. Download original images.
2. Extract dataset.
3. Inspect folder structure.
4. Detect duplicate images.
5. Remove corrupted images.
6. Check class distribution.
7. Split original images into
   training, validation and testing.
8. Apply augmentation only to training data.

## 5. Dataset Split

Training: 70%
Validation: 15%
Testing: 15%

Splitting will be stratified using
the original fruit-condition categories.

## 6. License and Attribution

License: Creative Commons BY 4.0

Original authors and source will
be credited in the project README.

Dataset modifications will be documented.

The original dataset will not be
uploaded to our GitHub repository.