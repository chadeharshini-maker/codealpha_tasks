
# SnapSort – Smart Image Organizer

### CodeAlpha Python Programming Internship | Task 3

## Project Overview

SnapSort is a Python-based automation tool designed to organize image files automatically.

It scans a selected source folder, identifies supported image formats, and organizes them into month-wise folders based on their last-modified date.

## Features

- Automatic image scanning.
- Supports JPG, JPEG and PNG formats.
- Displays image name, file size and modification date.
- User confirmation before moving files.
- Month-wise image classification.
- Duplicate filename protection.
- Activity logging.
- Automatic CSV report generation.
- Error handling for file operations.

## Technologies Used

- Python 3
- pathlib
- shutil
- datetime
- logging
- csv

## Project Structure

```text
CodeAlpha_SnapSort/
│
├── snapsort.py
├── README.md
├── requirements.txt
│
├── source_images/
├── organized_images/
└── logs/
```

## Installation

Python 3 is required.

No external Python packages are needed.

## How to Run

1. Open the project in VS Code.
2. Place sample images inside the source_images folder.
3. Open the terminal.
4. Run the following command:

```bash
python snapsort.py
```

5. Review the image preview.
6. Enter Y to confirm organization.

## Output

Images are organized into folders based on their last-modified month.

Example:

```text
organized_images/
├── 2026-11/
└── 2026-12/
```

The logs folder contains:

- activity_log.txt
- organization_report.csv

## Safety Note

SnapSort moves image files from the source folder to the destination folder. Use backup copies when testing.

## Author

Harshini Chade

## Internship

CodeAlpha – Python Programming Internship

Task 3 – Task Automation with Python Scripts
