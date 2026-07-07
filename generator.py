from config import client, DEFAULT_MODEL
from prompts import SYSTEM_PROMPT, PROMPTS
from validator import validate_dataset

import json


def generate_dataset(config):

    dataset_type = config["dataset_type"]
    topic = config["topic"]
    num_samples = config["num_samples"]
    distribution = config["distribution"]

    if dataset_type not in PROMPTS:
        raise ValueError("Unsupported dataset type.")

    # -------------------------
    # Distribution
    # -------------------------

    if distribution == "random":

        distribution_instruction = (
            "Generate a realistic natural mixture of "
            "Positive, Neutral and Negative reviews."
        )

    else:

        positive_count = round(
            num_samples * distribution["positive"] / 100
        )

        neutral_count = round(
            num_samples * distribution["neutral"] / 100
        )

        negative_count = (
            num_samples
            - positive_count
            - neutral_count
        )

        distribution_instruction = f"""
Generate exactly:

Positive Reviews: {positive_count}

Neutral Reviews: {neutral_count}

Negative Reviews: {negative_count}
"""

    # -------------------------
    # Prompt
    # -------------------------

    user_prompt = PROMPTS[dataset_type].format(
        topic=topic,
        num_samples=num_samples,
        distribution_instruction=distribution_instruction
    )

    # -------------------------
    # Call LLM
    # -------------------------

    response = client.chat.completions.create(
        model=DEFAULT_MODEL,
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    )

    dataset = json.loads(
        response.choices[0].message.content
    )
    print(dataset)

    errors = validate_dataset(
    dataset,
    dataset_type
)

    if errors:
        raise ValueError(
        "\n".join(errors)
    )

    return dataset