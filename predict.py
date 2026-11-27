"""Recommend crops for a farm's soil and weather readings using the trained model.

Example:
    python predict.py --N 90 --P 42 --K 43 --temperature 20.9 --humidity 82 --ph 6.5 --rainfall 203

The model file is created by crop_recommendation.ipynb. joblib files are pickles,
so only load model files you created or trust.
"""

import argparse
import json
import math
import sys
from pathlib import Path

import joblib
import pandas as pd
import sklearn

DEFAULT_MODEL = Path(__file__).resolve().parent / "models" / "crop_recommender.joblib"

# Input name -> (help text, lowest allowed value, highest allowed value)
INPUTS = {
    "N": ("nitrogen content ratio in the soil", 0, None),
    "P": ("phosphorus content ratio in the soil", 0, None),
    "K": ("potassium content ratio in the soil", 0, None),
    "temperature": ("temperature in degrees Celsius", -50, 60),
    "humidity": ("relative humidity in percent", 0, 100),
    "ph": ("soil pH", 0, 14),
    "rainfall": ("rainfall in mm", 0, None),
}

DISPLAY_NAMES = {
    "kidneybeans": "Kidney beans",
    "pigeonpeas": "Pigeon peas",
    "mothbeans": "Moth beans",
    "mungbean": "Mung bean",
    "blackgram": "Black gram",
}


def display_name(label):
    """Turn a dataset label such as 'kidneybeans' into 'Kidney beans'."""
    return DISPLAY_NAMES.get(label, label.capitalize())


def load_model(path=DEFAULT_MODEL):
    """Load the saved model bundle and warn if scikit-learn versions differ."""
    bundle = joblib.load(path)
    if bundle["sklearn_version"] != sklearn.__version__:
        print(f"warning: the model was saved with scikit-learn {bundle['sklearn_version']}, "
              f"but {sklearn.__version__} is installed", file=sys.stderr)
    return bundle


def recommend(bundle, readings, top=5):
    """Return the `top` most likely crops as (label, probability) pairs, best first."""
    X = pd.DataFrame([readings], columns=bundle["features"])
    proba = bundle["pipeline"].predict_proba(X)[0]
    best = proba.argsort()[::-1][:top]
    return [(bundle["classes"][i], float(proba[i])) for i in best]


def outside_training_range(bundle, readings):
    """List the inputs that fall outside the range seen during training."""
    notes = []
    for name, value in readings.items():
        low, high = bundle["feature_ranges"][name]
        if not low <= value <= high:
            notes.append(f"{name}={value:g} is outside the training range {low:.1f} to {high:.1f}")
    return notes


def format_probability(p):
    return f"{p:6.1%}" if p >= 0.001 else " <0.1%"


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Recommend the most suitable crops for given soil and weather readings.")
    for name, (help_text, _, _) in INPUTS.items():
        parser.add_argument(f"--{name}", type=float, required=True, help=help_text)
    parser.add_argument("--top", type=int, default=5, help="how many crops to list (default: 5)")
    parser.add_argument("--model", type=Path, default=DEFAULT_MODEL, help="path to the saved model")
    parser.add_argument("--json", action="store_true", help="print JSON instead of a table")
    args = parser.parse_args(argv)

    for name, (_, low, high) in INPUTS.items():
        value = getattr(args, name)
        if not math.isfinite(value):
            parser.error(f"--{name} must be a number")
        if low is not None and value < low:
            parser.error(f"--{name} must be at least {low}")
        if high is not None and value > high:
            parser.error(f"--{name} must be at most {high}")
    if args.top < 1:
        parser.error("--top must be at least 1")
    if not args.model.is_file():
        parser.error(f"model file not found: {args.model} (run crop_recommendation.ipynb first)")
    return args


def main(argv=None):
    args = parse_args(argv)
    readings = {name: getattr(args, name) for name in INPUTS}
    bundle = load_model(args.model)
    ranking = recommend(bundle, readings, args.top)
    notes = outside_training_range(bundle, readings)

    if args.json:
        print(json.dumps({
            "model": bundle["model_name"],
            "inputs": readings,
            "recommendations": [{"crop": crop, "probability": float(f"{p:.4g}")}
                                for crop, p in ranking],
            "warnings": notes,
        }, indent=2))
        return 0

    print(f"Top {len(ranking)} crops ({bundle['model_name']}, "
          f"test accuracy {bundle['test_accuracy']:.1%}):")
    for rank, (crop, p) in enumerate(ranking, start=1):
        print(f"  {rank}. {display_name(crop):<13} {format_probability(p)}")
    sys.stdout.flush()
    for note in notes:
        print(f"note: {note}; treat this recommendation with caution", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
