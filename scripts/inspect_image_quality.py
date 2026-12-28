from pathlib import Path, PurePosixPath
from zipfile import ZipFile, BadZipFile
from collections import Counter, defaultdict
from PIL import Image, UnidentifiedImageError
import hashlib
import io


PROJECT_ROOT = Path(__file__).resolve().parents[1]

ZIP_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "fruit_fresh_rotten"
    / "Original Image.zip"
)

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}


def inspect_images():

    if not ZIP_PATH.exists():
        print("Dataset archive not found!")
        return

    dimensions = Counter()
    color_modes = Counter()
    duplicates = defaultdict(list)

    valid_images = 0
    corrupted_images = 0

    try:
        with ZipFile(ZIP_PATH, "r") as archive:

            image_files = [
                item for item in archive.infolist()
                if not item.is_dir()
                and PurePosixPath(item.filename).suffix.lower()
                in IMAGE_EXTENSIONS
            ]

            print("Total images to inspect:", len(image_files))

            for index, item in enumerate(image_files, start=1):

                image_bytes = archive.read(item.filename)

                # Calculate exact image hash
                image_hash = hashlib.sha256(
                    image_bytes
                ).hexdigest()

                duplicates[image_hash].append(
                    item.filename
                )

                try:
                    with Image.open(io.BytesIO(image_bytes)) as image:

                        # Fully decode the image
                        image.load()

                        dimensions[image.size] += 1
                        color_modes[image.mode] += 1

                        valid_images += 1

                except (
                    UnidentifiedImageError,
                    OSError,
                    ValueError
                ):
                    corrupted_images += 1

                if index % 500 == 0:
                    print(f"Inspected {index} images...")

            duplicate_groups = {
                digest: paths
                for digest, paths in duplicates.items()
                if len(paths) > 1
            }

            duplicate_extras = sum(
                len(paths) - 1
                for paths in duplicate_groups.values()
            )

            print("\n" + "=" * 45)
            print("IMAGE QUALITY INSPECTION")
            print("=" * 45)

            print("Total images:", len(image_files))
            print("Valid images:", valid_images)
            print("Corrupted images:", corrupted_images)

            print("\nIMAGE DIMENSIONS")

            for size, count in dimensions.most_common():
                print(f"{size}: {count}")

            print("\nCOLOR MODES")

            for mode, count in color_modes.items():
                print(f"{mode}: {count}")


            print("\nDUPLICATE INSPECTION")

            print("Duplicate groups:", len(duplicate_groups))
            print("Extra duplicate files:", duplicate_extras)

            for group_number, (digest, paths) in enumerate(
                duplicate_groups.items(), start=1
            ):

                print(f"\nDuplicate Group {group_number}")

                for path in paths:
                    image_path = PurePosixPath(path)

                    class_name = image_path.parent.name

                    print("File:", image_path.name)
                    print("Class:", class_name)
                    print("Full path:", path)

            
            

            print("\nIMAGE INSPECTION COMPLETED")

    except BadZipFile:
        print("Invalid ZIP archive.")

    except OSError as error:
        print("File access error:", error)


if __name__ == "__main__":
    inspect_images()