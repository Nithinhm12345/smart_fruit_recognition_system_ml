from pathlib import Path, PurePosixPath
from zipfile import ZipFile, BadZipFile
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]

ZIP_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "fruit_fresh_rotten"
    / "Original Image.zip"
)

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}


def inspect_class_distribution():

    if not ZIP_PATH.exists():
        print("Dataset archive not found!")
        return

    try:
        with ZipFile(ZIP_PATH, "r") as archive:

            class_counts = Counter()

            for item in archive.infolist():

                if item.is_dir():
                    continue

                image_path = PurePosixPath(item.filename)

                if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
                    continue

                # Get the immediate parent folder
                class_name = image_path.parent.name

                if class_name == "Original Image":
                    class_name = "UNCLASSIFIED"

                class_counts[class_name] += 1

            print("=" * 45)
            print("FRUIT CLASS DISTRIBUTION")
            print("=" * 45)

            total_images = 0

            for class_name, count in sorted(class_counts.items()):

                print(f"{class_name:<25}: {count}")

                total_images += count

            print("-" * 45)
            print("Total classes:", len(class_counts))
            print("Total images:", total_images)

            print("=" * 45)

    except BadZipFile:
        print("Invalid ZIP archive.")

    except OSError as error:
        print("File access error:", error)


if __name__ == "__main__":
    inspect_class_distribution()