def predict_hotspot(
        model,
        latitude,
        longitude,
        crime_count):

    result = model.predict([
        [
            latitude,
            longitude,
            crime_count
        ]
    ])

    return result[0]