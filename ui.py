import os
import gradio as gr
import pandas as pd
from generator import generate_dataset
from exporter import export_csv, export_json


def toggle_distribution(mode):
    return gr.update(visible=mode == "custom")


def generate(dataset_type, topic, num_samples, distribution, positive, neutral, negative):

    if not topic.strip():
        return "⚠️ Please enter a topic.", "", None, None, None

    if distribution == "custom":
        total = positive + neutral + negative
        if total != 100:
            return f"⚠️ Must total 100%. Currently: {total}%", "", None, None, None

    config = {
        "dataset_type": dataset_type,
        "topic": topic.strip(),
        "num_samples": int(num_samples),
        "distribution": distribution if distribution == "random" else {
            "positive": positive,
            "neutral": neutral,
            "negative": negative
        }
    }

    try:
        dataset = generate_dataset(config)
    except Exception as e:
        return f"❌ Error: {str(e)}", "", None, None, None

    csv = export_csv(dataset)
    json = export_json(dataset)

    records = dataset.get("reviews") or dataset.get("tickets") or []
    df = pd.DataFrame(records)

    summary = f"""
### ✅ Done!
| | |
|---|---|
| **Type** | {dataset['dataset_type']} |
| **Topic** | {dataset['topic']} |
| **Records** | {len(records)} |
"""

    return "✅ Dataset generated successfully!", summary, df, csv, json


with gr.Blocks(title="Synthetic Dataset Studio", theme=gr.themes.Soft()) as demo:

    gr.Markdown("""
    # 🚀 Synthetic Dataset Studio
    Generate realistic AI-powered datasets for testing and demos.
    ---
    """)

    dataset_type = gr.Dropdown(
        choices=[
            "customer_reviews",
            "restaurant_reviews",
            "hotel_reviews",
            "support_tickets"
        ],
        value="customer_reviews",
        label="Dataset Type",
        info="What kind of dataset to generate"
    )

    topic = gr.Textbox(
        label="Topic",
        placeholder="e.g. iPhone 16, McDonald's, Marriott Hotel...",
        info="Be specific for better quality"
    )

    num_samples = gr.Slider(
        minimum=10,
        maximum=30,
        value=20,
        step=10,
        label="Number of Records",
        info="Keep between 10-30 for best results"
    )

    distribution = gr.Radio(
        choices=["random", "custom"],
        value="random",
        label="Sentiment Distribution",
        info="Random = natural mix | Custom = you decide"
    )

    with gr.Column(visible=False) as custom_box:
        gr.Markdown("**Custom split — must total 100%**")
        positive = gr.Slider(0, 100, value=40, step=5, label="Positive %")
        neutral = gr.Slider(0, 100, value=30, step=5, label="Neutral %")
        negative = gr.Slider(0, 100, value=30, step=5, label="Negative %")

    btn = gr.Button("✨ Generate Dataset", variant="primary", size="lg")

    gr.Markdown("---")

    status = gr.Markdown("_Results will appear here after generation..._")

    summary = gr.Markdown()

    preview = gr.Dataframe(
        label="📊 Preview",
        interactive=False,
        wrap=True,
        max_height=400
    )

    gr.Markdown("### 💾 Download")

    with gr.Row():
        csv_file = gr.File(label="📄 CSV")
        json_file = gr.File(label="📋 JSON")

    distribution.change(
        fn=toggle_distribution,
        inputs=distribution,
        outputs=custom_box
    )

    btn.click(
        fn=generate,
        inputs=[dataset_type, topic, num_samples, distribution, positive, neutral, negative],
        outputs=[status, summary, preview, csv_file, json_file]
    )

if __name__ == "__main__":
    demo.launch(
        server_name=os.getenv("GRADIO_SERVER_NAME", "0.0.0.0"),
        server_port=int(os.getenv("PORT", "7860")),
    )