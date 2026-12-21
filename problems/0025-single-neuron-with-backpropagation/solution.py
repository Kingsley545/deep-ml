import numpy as np


def train_neuron(
    features: np.ndarray,
    labels: np.ndarray,
    initial_weights: np.ndarray,
    initial_bias: float,
    learning_rate: float,
    epochs: int,
) -> tuple[np.ndarray, float, list[float]]:
    """
    Train a single sigmoid neuron using full-batch gradient descent on MSE loss.

    Returns the final weights, final bias, and the MSE recorded at the start
    of each epoch, all rounded to four decimal places.
    """
    X = np.asarray(features, dtype=float)
    y = np.asarray(labels, dtype=float)
    weights = np.array(initial_weights, dtype=float)  # copy, so the input isn't modified
    bias = float(initial_bias)
    n_samples = X.shape[0]
    mse_values = []

    for _ in range(epochs):
        # Forward pass over the whole batch
        z = X @ weights + bias
        predictions = 1.0 / (1.0 + np.exp(-np.clip(z, -500, 500)))

        # Loss using the weights at the start of this epoch
        errors = predictions - y
        mse_values.append(round(float(np.mean(errors ** 2)), 4))

        # Backpropagation (chain rule): dL/dz = dL/dp * dp/dz
        delta = (2.0 / n_samples) * errors * predictions * (1.0 - predictions)
        grad_weights = X.T @ delta
        grad_bias = np.sum(delta)

        # One update per epoch
        weights -= learning_rate * grad_weights
        bias -= learning_rate * grad_bias

    return np.round(weights, 4), round(float(bias), 4), mse_values