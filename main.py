from preprocessing import load_data
from train_model import train_model
from predict import predict_hotspot
from visualize import show_hotspots

def main():

    X_train, X_test, y_train, y_test = load_data()

    model = train_model(
        X_train,
        y_train
    )

    prediction = predict_hotspot(
        model,
        31.55,
        74.39,
        17
    )

    if prediction == 1:
        print("High Crime Hotspot")
    else:
        print("Low Crime Area")

    show_hotspots()

if __name__ == "__main__":
    main()