REVIEW_SENTIMENTS = {
    "Positive",
    "Neutral",
    "Negative"
}


def validate_dataset(dataset, dataset_type):
    """
    Generic validator for all supported datasets.
    """

    errors = []

    # -------------------------
    # Required top-level fields
    # -------------------------

    required = [
        "dataset_type",
        "topic"
    ]

    for field in required:
        if field not in dataset:
            errors.append(f"Missing field: {field}")

    # -------------------------
    # Dataset structure
    # -------------------------

    if dataset_type == "support_tickets":
        collection_name = "tickets"
        total_name = "total_tickets"
    else:
        collection_name = "reviews"
        total_name = "total_reviews"

    if collection_name not in dataset:
        errors.append(f"Missing field: {collection_name}")

    if total_name not in dataset:
        errors.append(f"Missing field: {total_name}")

    if errors:
        return errors

    items = dataset[collection_name]

    # -------------------------
    # Count validation
    # -------------------------

    if len(items) == 0:
        errors.append("Dataset contains no records.")

    # -------------------------
    # Record validation
    # -------------------------

    for index, item in enumerate(items, start=1):

        for key, value in item.items():

            if value is None:
                errors.append(
                    f"Record {index}: {key} cannot be None."
                )

            elif isinstance(value, str) and not value.strip():
                errors.append(
                    f"Record {index}: {key} cannot be empty."
                )

        # -------------------------
        # Validate review sentiment ONLY
        # -------------------------

        if dataset_type != "support_tickets":

            sentiment = item.get("sentiment")

            if sentiment not in REVIEW_SENTIMENTS:
                errors.append(
                    f"Record {index}: Invalid sentiment."
                )

    return errors