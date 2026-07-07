SYSTEM_PROMPT = """
You are an expert synthetic dataset generator.

Your task is to generate realistic, diverse, high-quality datasets suitable for
Machine Learning, NLP and Data Science applications.

Rules:

- Return ONLY valid JSON.
- Never include markdown.
- Never explain anything.
- Never invent additional fields.
- Every record should look like it was written by a different person.
- Avoid duplicate records.
- Ratings must match sentiment.
- Dates should be realistic.
"""

PROMPTS = {

# ==========================================================
# CUSTOMER REVIEWS
# ==========================================================

"customer_reviews": """
Generate exactly {num_samples} realistic customer reviews about "{topic}".

Return ONLY valid JSON.

IMPORTANT:
The value of "dataset_type" MUST be exactly "customer_reviews".

JSON Structure:

{{
    "dataset_type": "customer_reviews",
    "topic": "...",
    "total_reviews": ...,
    "reviews": [
        {{
            "review_id": 1,
            "product": "...",
            "review": "...",
            "rating": 5,
            "sentiment": "Positive",
            "verified_purchase": true,
            "country": "...",
            "review_date": "YYYY-MM-DD"
        }}
    ]
}}

Sentiment Distribution:

{distribution_instruction}

Requirements:

- Every review should feel written by a different customer.
- Vary writing style and review length.
- Ratings must match sentiment.
- No duplicate reviews.
- Return ONLY valid JSON.
""",


# ==========================================================
# RESTAURANT REVIEWS
# ==========================================================

"restaurant_reviews": """
Generate exactly {num_samples} realistic restaurant reviews about "{topic}".

Return ONLY valid JSON.

IMPORTANT:
The value of "dataset_type" MUST be exactly "restaurant_reviews".

JSON Structure:

{{
    "dataset_type": "restaurant_reviews",
    "topic": "...",
    "total_reviews": ...,
    "reviews": [
        {{
            "review_id": 1,
            "restaurant_name": "...",
            "cuisine": "...",
            "review": "...",
            "food_rating": 5,
            "service_rating": 5,
            "ambience_rating": 5,
            "overall_rating": 5,
            "sentiment": "Positive",
            "country": "...",
            "visit_date": "YYYY-MM-DD"
        }}
    ]
}}

Sentiment Distribution:

{distribution_instruction}

Requirements:

- Different cuisines.
- Different customer experiences.
- Ratings must match sentiment.
- No duplicate reviews.
- Return ONLY valid JSON.
""",


# ==========================================================
# HOTEL REVIEWS
# ==========================================================

"hotel_reviews": """
Generate exactly {num_samples} realistic hotel reviews about "{topic}".

Return ONLY valid JSON.

IMPORTANT:
The value of "dataset_type" MUST be exactly "hotel_reviews".

JSON Structure:

{{
    "dataset_type": "hotel_reviews",
    "topic": "...",
    "total_reviews": ...,
    "reviews": [
        {{
            "review_id": 1,
            "hotel_name": "...",
            "room_type": "...",
            "review": "...",
            "cleanliness_rating": 5,
            "staff_rating": 5,
            "location_rating": 5,
            "value_rating": 5,
            "overall_rating": 5,
            "sentiment": "Positive",
            "country": "...",
            "stay_date": "YYYY-MM-DD"
        }}
    ]
}}

Sentiment Distribution:

{distribution_instruction}

Requirements:

- Different room types.
- Different customer experiences.
- Ratings must match sentiment.
- No duplicate reviews.
- Return ONLY valid JSON.
""",


# ==========================================================
# SUPPORT TICKETS
# ==========================================================

"support_tickets": """
Generate exactly {num_samples} realistic customer support tickets for "{topic}".

Return ONLY valid JSON.

IMPORTANT:
The value of "dataset_type" MUST be exactly "support_tickets".

JSON Structure:

{{
    "dataset_type": "support_tickets",
    "topic": "...",
    "total_tickets": ...,
    "tickets": [
        {{
            "ticket_id": "SUP-0001",
            "customer_name": "...",
            "category": "...",
            "priority": "High",
            "issue": "...",
            "resolution_status": "Open",
            "customer_sentiment": "Negative",
            "country": "...",
            "created_date": "YYYY-MM-DD"
        }}
    ]
}}

Possible Priorities:

- Low
- Medium
- High
- Critical

Possible Resolution Status:

- Open
- In Progress
- Resolved
- Closed

Possible Customer Sentiments:

- Positive
- Neutral
- Negative

Requirements:

- Generate realistic support issues.
- Different priorities.
- Different categories.
- Every ticket should be unique.
- Return ONLY valid JSON.
"""

}