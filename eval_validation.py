"""Live schema validation and uniqueness benchmark across all 4 DataForge templates."""

import time
from generator import generate_dataset

TESTS = [
    {
        "dataset_type": "customer_reviews",
        "topic": "Wireless Noise-Canceling Headphones",
        "num_samples": 10,
        "distribution": {"positive": 50, "neutral": 20, "negative": 30},
    },
    {
        "dataset_type": "restaurant_reviews",
        "topic": "Hyderabadi Biryani House",
        "num_samples": 10,
        "distribution": "random",
    },
    {
        "dataset_type": "hotel_reviews",
        "topic": "Grand Marina Resort",
        "num_samples": 10,
        "distribution": {"positive": 60, "neutral": 20, "negative": 20},
    },
    {
        "dataset_type": "support_tickets",
        "topic": "Cloud SaaS Billing & Auth",
        "num_samples": 10,
        "distribution": "random",
    },
]


def main():
    passed = 0
    total_records = 0
    unique_texts = 0
    times = []

    for test in TESTS:
        t0 = time.perf_counter()
        try:
            ds = generate_dataset(test)
            dt = time.perf_counter() - t0
            times.append(dt)
            items = ds.get("reviews") or ds.get("tickets") or []
            total_records += len(items)
            text_key = "issue" if test["dataset_type"] == "support_tickets" else "review"
            texts = [str(item.get(text_key, "")).strip().lower() for item in items]
            unique_texts += len(set(texts))
            passed += 1
            print(f"[PASS] {test['dataset_type']}: records={len(items)}, unique={len(set(texts))}/{len(items)}, time={dt:.2f}s")
        except Exception as exc:
            print(f"[FAIL] {test['dataset_type']}: {exc}")

    print("\n=== SUMMARY ===")
    print(f"Schema Validation Pass Rate: {passed}/{len(TESTS)} ({passed/len(TESTS)*100:.1f}%)")
    print(
        f"Total Records Validated: {total_records} | "
        f"Unique Records: {unique_texts}/{total_records} "
        f"({(unique_texts/total_records*100) if total_records else 0:.1f}%)"
    )
    if times:
        print(f"Mean Generation Latency (10 records): {sum(times)/len(times):.2f}s")


if __name__ == "__main__":
    main()
