"""
Projec path configuration.

This module centralizes all important paths used in the project.
"""


from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]


# Dataset directory
DATASET_ROOT = PROJECT_ROOT / "data" / "KITTI"

IMAGE_DIR = DATASET_ROOT / "training" / "image_2"

LABEL_DIR = DATASET_ROOT / "training" / "label_2"

CALIB_DIR = DATASET_ROOT / "training" / "calib"


# Training output directory
ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"


if __name__ == "__main__":
    print("Project Root:")
    print(PROJECT_ROOT)

    print("\nDataset Root:")
    print(DATASET_ROOT)