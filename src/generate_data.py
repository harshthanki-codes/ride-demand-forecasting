import pandas as pd
import numpy as np
import os

def generate_data():
    np.random.seed(42)

    date_range = pd.date_range("2023-01-01", "2023-03-31", freq="h")

    locations = ["A", "B", "C", "D", "E"]
    weather_options = ["sunny", "rainy", "cloudy"]

    data = {
        "timestamp": date_range,
        "location": np.random.choice(locations, len(date_range)),
        "weather": np.random.choice(weather_options, len(date_range)),
        "demand": np.random.randint(20, 200, len(date_range))
    }

    df = pd.DataFrame(data)

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_path = os.path.join(base_dir, "data", "ride_demand.csv")

    df.to_csv(output_path, index=False)
    print("Dataset saved to:", output_path)

if __name__ == "__main__":
    generate_data()
