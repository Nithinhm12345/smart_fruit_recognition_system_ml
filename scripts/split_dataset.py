from pathlib import Path
from collections import Counter
import random
import shutil
import csv


PROJECT_ROOT = Path(__file__).resolve().parents[1]

SOURCE_DIR = PROJECT_ROOT / "data" / "interim" / "cleaned"

OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"

REPORT_PATH = PROJECT_ROOT / "data" / "interim" / "dataset_split_summary.csv"

MANIFEST_PATH = PROJECT_ROOT / "data" / "interim" / "dataset_manifest.csv"

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}

RANDOM_SEED = 42


def calculate_split_counts(total):

    train_count = round(total * 0.70)

    remaining = total - train_count

    validation_count = round(remaining * 0.5)

    test_count = remaining - validation_count

    return train_count, validation_count, test_count


def split_dataset():

    if not SOURCE_DIR.exists():
        print("Cleaned dataset folder not found!")
        return

    if OUTPUT_DIR.exists() and any(OUTPUT_DIR.rglob("*")):
        print("Processed folder is not empty.")
        print("Please inspect existing files before running again.")
        return

    class_folders = sorted(
        folder for folder in SOURCE_DIR.iterdir()
        if folder.is_dir()
    )

    if not class_folders:
        print("No category folders found!")
        return

    rng = random.Random(RANDOM_SEED)

    split_counts = Counter()

    manifest_records = []

    summary_records = []

    for class_folder in class_folders:

        class_name = class_folder.name

        if class_name.startswith("Fresh"):
            freshness = "Fresh"
            fruit_type = class_name[len("Fresh"):]

        elif class_name.startswith("Rotten"):
            freshness = "Rotten"
            fruit_type = class_name[len("Rotten"):]

        else:
            raise ValueError(
                f"Unexpected class folder: {class_name}"
            )

        image_files = sorted(
            file for file in class_folder.iterdir()
            if file.is_file()
            and file.suffix.lower() in IMAGE_EXTENSIONS
        )

        total = len(image_files)

        if total == 0:
            raise ValueError(
                f"No images found in {class_name}"
            )

        rng.shuffle(image_files)

        train_count, val_count, test_count = (
            calculate_split_counts(total)
        )

        splits = {
            "train": image_files[:train_count],
            "validation": image_files[
                train_count:train_count + val_count
            ],
            "test": image_files[
                train_count + val_count:
            ]
        }

        summary_records.append({
            "class_name": class_name,
            "total": total,
            "train": len(splits["train"]),
            "validation": len(splits["validation"]),
            "test": len(splits["test"])
        })

        for split_name, files in splits.items():

            destination = (
                OUTPUT_DIR
                / split_name
                / class_name
            )

            destination.mkdir(
                parents=True,
                exist_ok=True
            )

            for image_file in files:

                destination_file = (
                    destination / image_file.name
                )

                # Copy rather than move original cleaned images
                shutil.copy2(
                    image_file,
                    destination_file
                )

                relative_path = destination_file.relative_to(
                    PROJECT_ROOT
                )

                manifest_records.append({
                    "split": split_name,
                    "class_name": class_name,
                    "fruit_type": fruit_type,
                    "freshness": freshness,
                    "image_path": str(relative_path),
                    "filename": image_file.name
                })

                split_counts[split_name] += 1

    # Save category-wise summary
    with open(
        REPORT_PATH,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        fieldnames = [
            "class_name",
            "total",
            "train",
            "validation",
            "test"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(summary_records)

    # Save image-level manifest
    with open(
        MANIFEST_PATH,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        fieldnames = [
            "split",
            "class_name",
            "fruit_type",
            "freshness",
            "image_path",
            "filename"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(manifest_records)

    print("\nDATASET SPLITTING REPORT")
    print("=" * 45)

    print("Total categories:", len(class_folders))

    print("\nSPLIT COUNTS")

    total_images = sum(split_counts.values())

    for split_name in ["train", "validation", "test"]:

        count = split_counts[split_name]

        percentage = count / total_images * 100

        print(
            f"{split_name:<15}: {count} "
            f"({percentage:.2f}%)"
        )

    print("-" * 45)

    print("Total images:", total_images)

    print("\nSUMMARY FILE:", REPORT_PATH)

    print("MANIFEST FILE:", MANIFEST_PATH)

    print("\nDATASET SPLITTING COMPLETED")


if __name__ == "__main__":
    split_dataset()