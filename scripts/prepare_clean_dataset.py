from pathlib import Path, PurePosixPath
from zipfile import ZipFile, BadZipFile
from collections import Counter
import hashlib
import csv


PROJECT_ROOT = Path(__file__).resolve().parents[1]

ZIP_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "fruit_fresh_rotten"
    / "Original Image.zip"
)

CLEAN_DIR = PROJECT_ROOT / "data" / "interim" / "cleaned"

REPORT_PATH = (
    PROJECT_ROOT
    / "data"
    / "interim"
    / "duplicate_report.csv"
)

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}


def prepare_dataset():

    if not ZIP_PATH.exists():
        print("Original dataset not found!")
        return

    if any(p.is_file() for p in CLEAN_DIR.rglob("*")) if CLEAN_DIR.exists() else False:
        print("Cleaned dataset already contains files.")
        print("Review the existing output before running again.")
        return

    CLEAN_DIR.mkdir(parents=True, exist_ok=True)

    seen_hashes = {}
    duplicate_records = []
    label_conflicts = []
    class_counts = Counter()

    total_images = 0
    extracted_images = 0

    try:
        with ZipFile(ZIP_PATH, "r") as archive:

            for item in archive.infolist():

                if item.is_dir():
                    continue

                image_path = PurePosixPath(item.filename)

                if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
                    continue

                if len(image_path.parts) < 3:
                    continue

                class_name = image_path.parent.name

                image_data = archive.read(item)
                image_hash = hashlib.sha256(
                    image_data
                ).hexdigest()

                total_images += 1

                # Check whether the image already exists
                if image_hash in seen_hashes:

                    previous_class, previous_file = (
                        seen_hashes[image_hash]
                    )

                    if previous_class != class_name:

                        label_conflicts.append({
                            "duplicate_file": item.filename,
                            "original_file": previous_file,
                            "first_class": previous_class,
                            "second_class": class_name
                        })

                    else:

                        duplicate_records.append({
                            "duplicate_file": item.filename,
                            "retained_file": previous_file,
                            "class_name": class_name,
                            "sha256": image_hash
                        })

                    continue

                # Remember the first occurrence
                seen_hashes[image_hash] = (
                    class_name,
                    item.filename
                )

                # Save unique image
                output_folder = CLEAN_DIR / class_name
                output_folder.mkdir(
                    parents=True,
                    exist_ok=True
                )

                output_path = output_folder / image_path.name
                output_path.write_bytes(image_data)

                extracted_images += 1
                class_counts[class_name] += 1

        # Save duplicate report
        with open(
            REPORT_PATH,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "duplicate_file",
                    "retained_file",
                    "class_name",
                    "sha256"
                ]
            )

            writer.writeheader()
            writer.writerows(duplicate_records)

        print("\nDATASET CLEANING REPORT")
        print("=" * 40)

        print("Original images:", total_images)
        print("Unique images extracted:", extracted_images)
        print("Duplicate copies skipped:", len(duplicate_records))
        print("Label conflicts:", len(label_conflicts))

        print("\nCLEANED CLASS DISTRIBUTION")

        for class_name, count in sorted(class_counts.items()):
            print(f"{class_name:<25}: {count}")

        print("\nDuplicate report:", REPORT_PATH)

        if label_conflicts:
            print("\nWARNING: Different-label duplicates found.")
            print("Do not use this dataset until they are reviewed.")

        print("\nDATASET PREPARATION COMPLETED")

    except BadZipFile:
        print("Invalid ZIP archive.")

    except OSError as error:
        print("File operation error:", error)


if __name__ == "__main__":
    prepare_dataset()