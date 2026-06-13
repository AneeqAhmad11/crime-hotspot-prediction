import pandas as pd
import matplotlib.pyplot as plt

def show_hotspots():

    df = pd.read_csv(
        "data/crime_data.csv"
    )

    plt.scatter(
        df["Longitude"],
        df["Latitude"],
        c=df["Hotspot"]
    )

    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.title("Crime Hotspots")

    plt.show()