from typing import Tuple

import pandas as pd
from sklearn.preprocessing import StandardScaler


def scale_data(X_train: pd.DataFrame, X_test: pd.DataFrame) -> Tuple:
    """Standardize training and testing input features."""

    scaler = StandardScaler()

    # Learn the mean and standard deviation from training data,
    # then use them to scale the training data.
    X_train_scaled = scaler.fit_transform(X_train)

    # Use the training-data scaling values on the testing data.
    X_test_scaled = scaler.transform(X_test)

    return X_train_scaled, X_test_scaled, scaler


if __name__ == "__main__":
    scale_data()
