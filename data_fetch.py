import requests
import pandas as pd
import random

def fetch_data():
    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)
    users = response.json()

    df = pd.DataFrame(users)

    # Simulate business data
    df["booking_value"] = [random.randint(100, 2000) for _ in range(len(df))]
    df["date"] = pd.Timestamp.today()

    return df