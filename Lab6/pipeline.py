import sys
import json
import joblib
import numpy as np
import os


FEATURE_NAMES = [
    "HighBP",
    "HighChol",
    "GenHlth",
    "DiffWalk",
    "BMICat"
]


def validate_input(features):

    if len(features) != 5:
        raise ValueError(
            "Exactly 5 features required"
        )

    for value in features:

        if not isinstance(
            value,
            (int, float)
        ):
            raise ValueError(
                "Features must be numeric"
            )


def main():
    try:
        args = sys.argv[1:]

        if len(args) == 1:
            input_data = json.loads(args[0])
            features = [input_data[name] for name in FEATURE_NAMES]
        
        else:
            features = [int(x) for x in args]

        validate_input(features)

        X = np.array([features])

        SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

        MODEL_PATH = os.path.join(SCRIPT_DIR, "diabetes_model.pkl")

        model = joblib.load(MODEL_PATH)

        prediction = model.predict(X)[0]

        probabilities = model.predict_proba(X)[0]

        result = {
            "prediction": int(prediction),
            "probabilities": {
                "No Diabetes": float(probabilities[0]),
                "Prediabetes": float(probabilities[1]),
                "Diabetes": float(probabilities[2]),
            },
            "status": "success"
        }

        print(
            json.dumps(
                result,
                indent=4
            )
        )

    except Exception as e:

        error_result = {
            "status": "error",
            "message": str(e)
        }

        print(
            json.dumps(
                error_result,
                indent=4
            )
        )


if __name__ == "__main__":
    main()