import csv
import json
import os
from datetime import datetime

# -----------------------------
# Configuration
# -----------------------------
DATASET_DIR = "datasets"

os.makedirs(DATASET_DIR, exist_ok=True)


# -----------------------------
# Generate Unique Filename
# -----------------------------
def generate_filename(dataset_type, extension):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    return os.path.join(
        DATASET_DIR,
        f"{dataset_type}_{timestamp}.{extension}"
    )


# -----------------------------
# Export JSON
# -----------------------------
def export_json(dataset):

    dataset_type = dataset["dataset_type"].lower().replace(" ", "_")

    filename = generate_filename(
        dataset_type,
        "json"
    )

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            dataset,
            file,
            indent=4,
            ensure_ascii=False
        )

    return filename


# -----------------------------
# Export CSV
# -----------------------------
def export_csv(dataset):

    dataset_type = dataset["dataset_type"].lower().replace(" ", "_")

    if "reviews" in dataset:
        records = dataset["reviews"]
    elif "tickets" in dataset:
        records = dataset["tickets"]
    else:
        raise ValueError("Unsupported dataset structure.")

    if not records:
        raise ValueError("Dataset contains no records.")

    filename = generate_filename(
        dataset_type,
        "csv"
    )

    fieldnames = records[0].keys()

    with open(
        filename,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        writer.writerows(records)

    return filename