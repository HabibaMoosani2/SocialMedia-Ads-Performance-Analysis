import csv


def save_cleaned_data(data, filename="cleaned_campaign_data.csv"):
    if not data:
        return

    fieldnames = list(data[0].keys())
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    print("Cleaned data saved to", filename)


def save_group_report(results, filename):
    if not results:
        return

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)
    print("Analysis saved to", filename)


def save_text_report(summary, platform_results, type_results,
                     top_campaigns, bottom_campaigns, recommendations,
                     filename="final_report.txt"):
    with open(filename, "w", encoding="utf-8") as file:
        file.write("SOCIAL MEDIA ADS PERFORMANCE ANALYSIS\n")
        file.write("=" * 42 + "\n\n")

        file.write("OVERALL SUMMARY\n")
        file.write("-" * 20 + "\n")
        for key, value in summary.items():
            file.write(f"{key}: {value}\n")

        file.write("\nPLATFORM / CHANNEL COMPARISON\n")
        file.write("-" * 30 + "\n")
        for item in platform_results:
            file.write(
                f"{item['Group']}: Average ROI = {item['Average ROI']}, "
                f"Average CTR = {item['Average CTR (%)']}%\n"
            )

        file.write("\nCAMPAIGN TYPE COMPARISON\n")
        file.write("-" * 25 + "\n")
        for item in type_results:
            file.write(
                f"{item['Group']}: Average ROI = {item['Average ROI']}, "
                f"Average conversion rate = {item['Average Conversion Rate (%)']}%\n"
            )

        file.write("\nTOP 5 CAMPAIGNS BY ROI\n")
        file.write("-" * 24 + "\n")
        for row in top_campaigns:
            file.write(
                f"Campaign ID: {row['Campaign_ID']} | ROI: {row['ROI']} | "
                f"Channel: {row['Channel_Used']}\n"
            )

        file.write("\nBOTTOM 5 CAMPAIGNS BY ROI\n")
        file.write("-" * 27 + "\n")
        for row in bottom_campaigns:
            file.write(
                f"Campaign ID: {row['Campaign_ID']} | ROI: {row['ROI']} | "
                f"Channel: {row['Channel_Used']}\n"
            )

        file.write("\nRECOMMENDATIONS\n")
        file.write("-" * 18 + "\n")
        for number, recommendation in enumerate(recommendations, start=1):
            file.write(f"{number}. {recommendation}\n")

        file.write("\nDATA LIMITATIONS\n")
        file.write("-" * 18 + "\n")
        file.write(
            "The dataset does not contain separate Ad_Spend, Revenue, Likes, Shares, "
            "Views or conversion-count columns. Therefore, true CPC based on ad spend, "
            "ROAS, revenue totals, likes and shares cannot be calculated. "
            "Acquisition_Cost is used only as a cost proxy for estimated CPC. "
            "ROI is reported as provided in the dataset and is not treated as ROAS.\n"
        )

    print("Final text report saved to", filename)
