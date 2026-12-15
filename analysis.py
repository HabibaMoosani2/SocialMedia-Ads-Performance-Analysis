from collections import defaultdict


def get_total_summary(data):
    total_campaigns = len(data)
    total_clicks = sum(row["Clicks"] for row in data)
    total_impressions = sum(row["Impressions"] for row in data)
    total_acquisition_cost = sum(row["Acquisition_Cost"] for row in data)
    average_conversion_rate = (
        sum(row["Conversion_Rate_Percentage"] for row in data) / total_campaigns
        if total_campaigns else 0
    )
    average_roi = (
        sum(row["ROI"] for row in data) / total_campaigns
        if total_campaigns else 0
    )

    return {
        "Total Campaigns": total_campaigns,
        "Total Clicks": total_clicks,
        "Total Impressions": total_impressions,
        "Total Acquisition Cost": round(total_acquisition_cost, 2),
        "Average Conversion Rate (%)": round(average_conversion_rate, 2),
        "Average ROI": round(average_roi, 2),
    }


def group_performance(data, group_column):
    """Compare campaigns by platform/channel or campaign type."""
    grouped = defaultdict(lambda: {
        "campaigns": 0,
        "clicks": 0,
        "impressions": 0,
        "cost": 0.0,
        "conversion_total": 0.0,
        "roi_total": 0.0
    })

    for row in data:
        group_name = row.get(group_column, "Unknown")
        grouped[group_name]["campaigns"] += 1
        grouped[group_name]["clicks"] += row["Clicks"]
        grouped[group_name]["impressions"] += row["Impressions"]
        grouped[group_name]["cost"] += row["Acquisition_Cost"]
        grouped[group_name]["conversion_total"] += row["Conversion_Rate_Percentage"]
        grouped[group_name]["roi_total"] += row["ROI"]

    results = []
    for name, values in grouped.items():
        count = values["campaigns"]
        ctr = (values["clicks"] / values["impressions"] * 100) if values["impressions"] else 0
        results.append({
            "Group": name,
            "Campaigns": count,
            "Clicks": values["clicks"],
            "Impressions": values["impressions"],
            "Average CTR (%)": round(ctr, 2),
            "Average Conversion Rate (%)": round(values["conversion_total"] / count, 2),
            "Average ROI": round(values["roi_total"] / count, 2),
            "Total Acquisition Cost": round(values["cost"], 2),
        })

    return sorted(results, key=lambda item: item["Average ROI"], reverse=True)


def get_top_and_bottom(data, count=5):
    top_campaigns = sorted(data, key=lambda row: row["ROI"], reverse=True)[:count]
    bottom_campaigns = sorted(data, key=lambda row: row["ROI"])[:count]
    return top_campaigns, bottom_campaigns


def make_recommendations(platform_results, type_results):
    recommendations = []

    if platform_results:
        best_platform = platform_results[0]
        recommendations.append(
            f"Review campaigns on {best_platform['Group']}: it has the highest average ROI among the channels."
        )

    if type_results:
        best_type = type_results[0]
        recommendations.append(
            f"Study {best_type['Group']} campaigns because this campaign type has the highest average ROI."
        )

    recommendations.append(
        "Check low-ROI campaigns and review their audience, channel, duration and campaign cost before changing budgets."
    )
    recommendations.append(
        "Test changes on a small budget first, then compare the results before scaling."
    )
    return recommendations


if __name__ == "__main__":
    # Run this file on its own to see the calculation and analysis step.
    from data_loader import load_data
    from data_cleaning import clean_data
    from calculations import calculate_metrics
    raw_data, columns = load_data()
    data = calculate_metrics(clean_data(raw_data))

    print("\nOVERALL SUMMARY")
    for key, value in get_total_summary(data).items():
        print(f"  {key}: {value}")

    print("\nCOMPARISON BY PLATFORM / CHANNEL")
    for item in group_performance(data, "Channel_Used"):
        print(f"  {item['Group']}: ROI {item['Average ROI']}, CTR {item['Average CTR (%)']}%")

    print("\nCOMPARISON BY CAMPAIGN TYPE")
    for item in group_performance(data, "Campaign_Type"):
        print(f"  {item['Group']}: ROI {item['Average ROI']}, "
              f"Conversion {item['Average Conversion Rate (%)']}%")
