import pandas as pd
from sklearn.model_selection import train_test_split

def load_data():

    df = pd.read_csv("data/crime_data.csv")

    X = df[[
        "Latitude",
        "Longitude",
        "CrimeCount"
    ]]

    y = df["Hotspot"]

    return train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )