import math
import numpy as np

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    # Your code here
    features = np.asarray(features, dtype=float)
    labels = np.asarray(labels, dtype=int)
    weights = np.asarray(weights, dtype=float)
    bias = np.asarray(bias, dtype=float)
    rows, cols = features.shape[0], features.shape[1]

    z = features @ weights + bias
    probabilities = 1 / (1 + np.exp(-z))
    mse = np.mean((probabilities - labels) ** 2)

    return np.round(probabilities, 4), np.round(mse, 4)