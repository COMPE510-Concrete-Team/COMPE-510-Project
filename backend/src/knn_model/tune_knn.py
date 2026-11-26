from sklearn.model_selection import GridSearchCV
from sklearn.neighbors import KNeighborsRegressor


def tune_knn(X_train_scaled, y_train):
    """Find the best KNN hperparameters using cross-validation."""

    model = KNeighborsRegressor()

    parameter_grid = {
        "n_neighbors": [1, 3, 5, 7, 9, 11, 15],
        "weights": ["uniform", "distance"],
    }

    search = GridSearchCV(
        estimator=model,
        param_grid=parameter_grid,
        cv=5,
        scoring="neg_root_mean_squared_error",
        n_jobs=-1,
    )

    search.fit(X_train_scaled, y_train)

    print("\nBest KNN parameters:", search.best_params_)
    print("Best validation RMSE:", -search.best_score_)

    return search.best_estimator_


if __name__ == "__main__":
    tune_knn()
