import numpy as np


def calculate_uncertainty(model, sample):

    # DataFrame'i sutun isimlerini koruyarak NumPy dizisine cevir
    sample_values = sample.to_numpy()

    tree_predictions = []

    for tree in model.estimators_:

        prediction = tree.predict(sample_values)

        tree_predictions.append(prediction[0])

    average_prediction = np.mean(tree_predictions)

    uncertainty = np.std(tree_predictions)

    if uncertainty > 10:
        level = "YUKSEK"

    elif uncertainty > 5:
        level = "ORTA"

    else:
        level = "DUSUK"

    return {
        "prediction": round(average_prediction, 2),
        "uncertainty": round(uncertainty, 2),
        "level": level
    }