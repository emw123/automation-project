from data_fetch import fetch_data
from data_process import process_data
from ai_insights import generate_ai_insights

def main():
    print("Running automation pipeline...\n")

    df = fetch_data()
    summary = process_data(df)
    ai_output = generate_ai_insights(summary)

    print("\nFinal AI Insights:\n", ai_output)

if __name__ == "__main__":
    main()