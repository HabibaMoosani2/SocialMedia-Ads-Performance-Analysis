from data_loader import load_data
from data_cleaning import clean_data, check_data_quality
from calculations import calculate_metrics
from analysis import (
    get_total_summary,
    group_performance,
    get_top_and_bottom,
    make_recommendations,
)
from visualization import create_visualizations
from report import (
    save_cleaned_data,
    save_group_report,
    save_text_report,
)


def main():
    print("=" * 48)
    print("SOCIAL MEDIA ADS PERFORMANCE ANALYSIS")
    print("=" * 48)

    # 1. Load the original CSV file.
    raw_data, columns = load_data()

    if not raw_data:
        print("The dataset is empty. Nothing to analyse.")
        return

    # 2. Check the dataset before cleaning.
    check_data_quality(raw_data, columns)

    # 3. Clean and convert the data.
    cleaned_data = clean_data(raw_data)

    # 4. Calculate performance metrics.
    analysed_data = calculate_metrics(cleaned_data)

    # 5. Prepare overall and group analysis.
    summary = get_total_summary(analysed_data)
    platform_results = group_performance(analysed_data, "Channel_Used")
    type_results = group_performance(analysed_data, "Campaign_Type")
    top_campaigns, bottom_campaigns = get_top_and_bottom(analysed_data, 5)
    recommendations = make_recommendations(platform_results, type_results)

    # 6. Create charts for the project presentation.
    create_visualizations(platform_results, type_results)

    print("\nOVERALL SUMMARY")
    print("----------------")
    for key, value in summary.items():
        print(f"{key}: {value}")

    print("\nTOP 5 CAMPAIGNS BY ROI")
    print("----------------------")
    for row in top_campaigns:
        print("Campaign ID:", row["Campaign_ID"], "| ROI:", row["ROI"])

    print("\nBOTTOM 5 CAMPAIGNS BY ROI")
    print("-------------------------")
    for row in bottom_campaigns:
        print("Campaign ID:", row["Campaign_ID"], "| ROI:", row["ROI"])

    print("\nRECOMMENDATIONS")
    print("----------------")
    for number, recommendation in enumerate(recommendations, start=1):
        print(f"{number}. {recommendation}")

    # 7. Save output files.
    save_cleaned_data(analysed_data)
    save_group_report(platform_results, "platform_analysis.csv")
    save_group_report(type_results, "campaign_type_analysis.csv")
    save_text_report(
        summary,
        platform_results,
        type_results,
        top_campaigns,
        bottom_campaigns,
        recommendations,
    )

    print("\nProject completed successfully!")
    print("Open final_report.txt to read the written report.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError) as error:
        print("\nData format issue:", error)
        print("Check that the CSV column names and values match the dataset.")
    except Exception as error:
        print("\nThe program stopped because of an unexpected error:", error)
