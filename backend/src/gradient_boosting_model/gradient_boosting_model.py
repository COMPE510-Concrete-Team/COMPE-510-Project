from sklearn.ensemble import GradientBoostingRegressor


def train_gradient_boosting(
    X_train_scaled,
    y_train,
    number_of_trees: int = 100,
    learning_rate: float = 0.1,
    max_depth: int = 3,
    subsample: float = 1.0,
) -> GradientBoostingRegressor:
    """Create and train a Gradient Boosting Regression model.

    The model starts from the average strength, then adds small decision
    trees one at a time. Each new tree is fit to the errors (residuals)
    that the trees before it still make, and only `learning_rate` of its
    output is added, so the model moves toward the answer in small steps,
    like gradient descent.
    """

    model = GradientBoostingRegressor(
        n_estimators=number_of_trees,  # how many trees to add in sequence
        learning_rate=learning_rate,  # how much each tree's correction counts
        max_depth=max_depth,  # how many questions each tree can ask
        subsample=subsample,  # fraction of training rows each tree sees
        random_state=43,  # same seed as the train/test split, for repeatability
    )

    model.fit(X_train_scaled, y_train)

    return model
