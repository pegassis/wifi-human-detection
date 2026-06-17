import joblib
import pandas as pd

# Load trained model
model = joblib.load("../models/human_detector.pkl")

print("Wi-Fi Human Detector Started")
print("Type 'exit' to quit.\n")

while True:
    value = input("Enter 5 features separated by commas:\n")

    if value.lower() == "exit":
        break

    try:
        features = list(map(float, value.split(",")))

        if len(features) != 5:
            print("Please enter exactly 5 values.\n")
            continue

        sample = pd.DataFrame(
            [features],
            columns=[
                "amplitude_mean",
                "amplitude_std",
                "signal_energy",
                "doppler_shift",
                "entropy",
            ],
        )

        prediction = model.predict(sample)[0]

        if prediction == 1:
            print("🚶 Human Detected\n")
        else:
            print("🏠 Empty Room\n")

    except Exception as e:
        print("Error:", e)