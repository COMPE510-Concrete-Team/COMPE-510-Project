from sklearn.linear_model import LinearRegression


def train_linear_regression(X_train, y_train) -> LinearRegression:
    """Train and return a linear regression model."""

    model = LinearRegression()
    model.fit(X_train, y_train)

    return model
