from sklearn.neighbors import KNeighborsRegressor


def train_knn(
    X_train_scaled, y_train, number_of_neighbors: int = 5, weights: str = "uniform"
) -> KNeighborsRegressor:
    """Create and train a KNN Regression model."""

    model = KNeighborsRegressor(n_neighbors=number_of_neighbors, weights=weights)

    model.fit(X_train_scaled, y_train)

    return model


if __name__ == "__main__":
    train_knn()
