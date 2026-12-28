"""Create a small visual preview of common fruit-image augmentations.

This script reads one image from data/processed/train/FreshApple and saves
five preview images under data/interim/augmentation_preview.
It does NOT modify the training, validation, or test datasets.
"""

from pathlib import Path
from PIL import Image, ImageOps, ImageEnhance, UnidentifiedImageError


# Find the project root from this script's location.
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Folder containing the training images for the FreshApple class.
SOURCE_DIR = PROJECT_ROOT / "data" / "processed" / "train" / "FreshApple"

# Folder where the preview images will be saved.
OUTPUT_DIR = PROJECT_ROOT / "data" / "interim" / "augmentation_preview"

# Keep preview files small. This resizing is only for the preview images;
# it does not change the original dataset or the future training pipeline.
PREVIEW_MAX_SIZE = (512, 512)


def main():
    """Load one training image and save five augmentation examples."""

    if not SOURCE_DIR.exists():
        print("Source folder not found:")
        print(SOURCE_DIR)
        print("Check that dataset splitting has completed successfully.")
        return

    image_files = sorted(
        path for path in SOURCE_DIR.iterdir()
        if path.is_file() and path.suffix.lower() in {".jpg", ".jpeg", ".png"}
    )

    if not image_files:
        print("No supported images found in:")
        print(SOURCE_DIR)
        return

    source_path = image_files[0]
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    try:
        with Image.open(source_path) as opened_image:
            # Convert to RGB so all preview transformations use the same mode.
            original = opened_image.convert("RGB")

            # Make a smaller copy for preview only, preserving aspect ratio.
            original.thumbnail(PREVIEW_MAX_SIZE, Image.Resampling.LANCZOS)

    except (UnidentifiedImageError, OSError) as error:
        print("Could not open the selected image:")
        print(source_path)
        print("Reason:", error)
        return

    # Create transformations from the same original preview.
    previews = {
        "01_original.png": original.copy(),
        "02_rotated_15_degrees.png": original.rotate(
            15,
            expand=True,
            resample=Image.Resampling.BICUBIC,
        ),
        "03_horizontal_flip.png": ImageOps.mirror(original),
        "04_brightness_1_2.png": ImageEnhance.Brightness(original).enhance(1.2),
        "05_contrast_1_3.png": ImageEnhance.Contrast(original).enhance(1.3),
    }

    print("Selected source image:", source_path)
    print("Original preview size:", original.size)
    print("\nSaving augmentation previews:")

    for filename, preview_image in previews.items():
        output_path = OUTPUT_DIR / filename
        preview_image.save(output_path, format="PNG")
        print("Saved:", output_path)

    print("\nAUGMENTATION PREVIEW COMPLETED")
    print("Output folder:", OUTPUT_DIR)
    print("Note: The original dataset was not modified.")


if __name__ == "__main__":
    main()
