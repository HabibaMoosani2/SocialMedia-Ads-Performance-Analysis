def calculate_metrics(data):
    """Calculate CTR, estimated CPC and conversion-rate percentage."""
    for row in data:
        clicks = row["Clicks"]
        impressions = row["Impressions"]
        acquisition_cost = row["Acquisition_Cost"]

        if impressions > 0:
            ctr = (clicks / impressions) * 100
        else:
            ctr = 0

        if clicks > 0:
            # Acquisition_Cost is used as a cost proxy because the dataset
            # does not provide a separate Ad_Spend column.
            estimated_cpc = acquisition_cost / clicks
        else:
            estimated_cpc = 0

        conversion_percentage = row["Conversion_Rate"] * 100

        row["CTR"] = round(ctr, 2)
        row["Estimated_CPC"] = round(estimated_cpc, 2)
        row["Conversion_Rate_Percentage"] = round(conversion_percentage, 2)

        # A simple label based on the campaign's conversion rate.
        if conversion_percentage >= 5:
            row["Performance"] = "High"
        elif conversion_percentage >= 2:
            row["Performance"] = "Average"
        else:
            row["Performance"] = "Low"

    print("\nPerformance metrics calculated!")
    return data
