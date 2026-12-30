
from pathlib import Path
from datetime import datetime
import shutil
import logging
import csv

# ==================================================
# CodeAlpha Internship - Task 3
# Project: SnapSort Smart Image Organizer
# ==================================================

BASE_DIR = Path(__file__).resolve().parent

SOURCE_DIR = BASE_DIR / "source_images"
OUTPUT_DIR = BASE_DIR / "organized_images"
LOG_DIR = BASE_DIR / "logs"

SUPPORTED_FORMATS = {".jpg", ".jpeg", ".png"}


def setup_workspace():
    """Prepare project folders and logging system."""

    for folder in [SOURCE_DIR, OUTPUT_DIR, LOG_DIR]:
        folder.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=LOG_DIR / "activity_log.txt",
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        encoding="utf-8"
    )


def scan_images():
    """Find supported image files in the source directory."""

    images = []

    for file in SOURCE_DIR.iterdir():
        if file.is_file() and file.suffix.lower() in SUPPORTED_FORMATS:
            images.append(file)

    return sorted(images, key=lambda item: item.name.lower())


def get_unique_path(folder, filename):
    """Generate a unique destination name without overwriting files."""

    original = Path(filename)
    destination = folder / original.name
    counter = 1

    while destination.exists():
        new_name = f"{original.stem}_copy{counter}{original.suffix}"
        destination = folder / new_name
        counter += 1

    return destination


def show_preview(images):
    """Display a preview of the detected images."""

    print("\n" + "=" * 72)
    print("                    SNAPSort FILE SCANNER")
    print("=" * 72)

    print(f"{'NO.':<6}{'FILE NAME':<32}{'SIZE':<14}{'MODIFIED DATE'}")
    print("-" * 72)

    for number, image in enumerate(images, start=1):
        try:
            size = image.stat().st_size / 1024
            modified = datetime.fromtimestamp(
                image.stat().st_mtime
            ).strftime("%d-%m-%Y")

            print(
                f"{number:<6}{image.name[:30]:<32}"
                f"{size:>8.2f} KB   {modified}"
            )

        except OSError as error:
            print(f"{number:<6}{image.name:<32} Unable to read: {error}")

    print("-" * 72)
    print(f"Total images detected: {len(images)}")


def move_and_classify(images):
    """Organize images into folders according to modification month."""

    records = []
    moved = 0
    failed = 0

    for image in images:
        try:
            modified_time = datetime.fromtimestamp(
                image.stat().st_mtime
            )

            month_folder = modified_time.strftime("%Y-%m")
            destination_folder = OUTPUT_DIR / month_folder

            destination_folder.mkdir(parents=True, exist_ok=True)

            destination = get_unique_path(
                destination_folder,
                image.name
            )

            shutil.move(str(image), str(destination))

            print(f"[MOVED] {image.name} -> {month_folder}")

            logging.info(
                "Moved %s to %s",
                image.name,
                destination
            )

            records.append([
                image.name,
                str(destination.relative_to(BASE_DIR)),
                "SUCCESS"
            ])

            moved += 1

        except (OSError, PermissionError) as error:

            print(f"[ERROR] {image.name}: {error}")

            logging.error(
                "Could not move %s: %s",
                image.name,
                error
            )

            records.append([
                image.name,
                "-",
                f"FAILED: {error}"
            ])

            failed += 1

    return moved, failed, records


def generate_report(records):
    """Create a CSV report of the organization process."""

    report_file = LOG_DIR / "organization_report.csv"

    with report_file.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Original File",
            "Destination",
            "Status"
        ])

        writer.writerows(records)

    return report_file


def display_summary(total, moved, failed, report):
    """Display final processing statistics."""

    print("\n" + "=" * 72)
    print("                     SNAPSort SUMMARY")
    print("=" * 72)

    print(f"Images scanned       : {total}")
    print(f"Successfully moved   : {moved}")
    print(f"Failed operations    : {failed}")
    print(f"CSV report generated : {report.name}")

    print("=" * 72)


def main():

    setup_workspace()

    print("\n")
    print("*" * 72)
    print("              SNAPSort - SMART IMAGE ORGANIZER")
    print("                    CodeAlpha Task 3")
    print("*" * 72)

    print("\nScanning source_images folder...")

    images = scan_images()

    if not images:
        print("\nNo supported images found.")
        print("Add JPG, JPEG or PNG images to source_images.")
        return

    show_preview(images)

    print("\nThis operation will MOVE the selected image files.")
    choice = input("Continue with organization? (Y/N): ").strip().lower()

    if choice not in ("y", "yes"):
        print("\nOperation cancelled. No images were moved.")
        logging.info("User cancelled the operation.")
        return

    print("\nStarting image organization...\n")

    moved, failed, records = move_and_classify(images)

    report = generate_report(records)

    display_summary(
        len(images),
        moved,
        failed,
        report
    )

    print("\nSnapSort completed successfully!")


if __name__ == "__main__":
    main()
