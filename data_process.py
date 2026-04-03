def process_data(df):
    df = df[["name", "email", "booking_value", "date"]]

    total_revenue = df["booking_value"].sum()
    avg_booking = df["booking_value"].mean()
    high_value = df[df["booking_value"] > 1000]

    top_customers = df.sort_values(by="booking_value", ascending=False).head(3)

    summary = f"""
Total Revenue: ${total_revenue}
Average Booking Value: ${avg_booking:.2f}
High Value Customers: {len(high_value)}

Top Customers:
{top_customers[['name', 'booking_value']].to_string(index=False)}
"""

    # Save outputs
    df.to_csv("cleaned_data.csv", index=False)
    with open("report.txt", "w") as f:
        f.write(summary)

    return summary