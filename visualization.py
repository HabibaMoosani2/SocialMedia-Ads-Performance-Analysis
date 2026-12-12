import matplotlib.pyplot as plt


def create_bar_chart(results, value_key, title, y_label, filename):
    """Create and save a simple bar chart from grouped analysis results."""
    if not results:
        print("No data available for", title)
        return

    labels = [item["Group"] for item in results]
    values = [item[value_key] for item in results]

    plt.figure(figsize=(10, 6))
    bars = plt.bar(labels, values)
    plt.title(title)
    plt.xlabel("Category")
    plt.ylabel(y_label)
    plt.xticks(rotation=25, ha="right")
    plt.grid(axis="y", linestyle="--", alpha=0.4)

    for bar, value in zip(bars, values):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{value:.2f}",
            ha="center",
            va="bottom"
        )

    plt.tight_layout()
    plt.savefig(filename, dpi=300)
    plt.close()
    print("Chart saved:", filename)


def create_visualizations(platform_results, type_results):
    """Save four charts for the final project and presentation."""
    create_bar_chart(
        platform_results,
        "Average ROI",
        "Average ROI by Platform / Channel",
        "Average ROI",
        "platform_roi_chart.png"
    )

    create_bar_chart(
        type_results,
        "Average ROI",
        "Average ROI by Campaign Type",
        "Average ROI",
        "campaign_type_roi_chart.png"
    )

    create_bar_chart(
        platform_results,
        "Average CTR (%)",
        "Average Click-Through Rate by Platform / Channel",
        "Average CTR (%)",
        "platform_ctr_chart.png"
    )

    create_bar_chart(
        type_results,
        "Average Conversion Rate (%)",
        "Average Conversion Rate by Campaign Type",
        "Average Conversion Rate (%)",
        "campaign_type_conversion_chart.png"
    )
