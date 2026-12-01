from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import GridSearchCV


def tune_gradient_boosting(X_train_scaled, y_train) -> GradientBoostingRegressor:
    """Find the best Gradient Boosting hyperparameters using cross-validation."""

    model = GradientBoostingRegressor(random_state=43)

    # 3 x 3 x 4 x 2 = 72 combinations, each checked with 5-fold cross-validation.
    parameter_grid = {
        "n_estimators": [100, 300, 500],
        "learning_rate": [0.05, 0.1, 0.2],
        "max_depth": [2, 3, 4, 5],
        "subsample": [0.8, 1.0],
    }

    search = GridSearchCV(
        estimator=model,
        param_grid=parameter_grid,
        cv=5,
        scoring="neg_root_mean_squared_error",
        n_jobs=-1,
    )

    search.fit(X_train_scaled, y_train)

    print("\nBest Gradient Boosting parameters:", search.best_params_)
    print("Best validation RMSE:", -search.best_score_)

    return search.best_estimator_
