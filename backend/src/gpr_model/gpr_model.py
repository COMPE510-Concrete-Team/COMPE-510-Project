from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import (
    ConstantKernel,
    Matern,
    WhiteKernel,
)


def train_gpr(
    X_train_scaled,
    y_train,
) -> GaussianProcessRegressor:
    """
    Create and train a Gaussian Process
    Regression model.
    """

    kernel = (
        ConstantKernel(
            1.0,
            (1e-3, 1e3),
        )
        * Matern(
            length_scale=1.0,
            nu=1.5,
        )
        + WhiteKernel(
            noise_level=1.0,
            noise_level_bounds=(1e-5, 1e1),
        )
    )

    model = GaussianProcessRegressor(
        kernel=kernel,
        random_state=42,
        n_restarts_optimizer=5,
        normalize_y=True,
    )

    model.fit(
        X_train_scaled,
        y_train,
    )

    return model


if __name__ == "__main__":
    train_gpr()