# Concrete Strength Prediction

A machine-learning application that predicts the compressive strength of concrete using ingredient quantities and curing age.

The project contains:

- A Python/FastAPI backend
- A Next.js frontend
- KNN Regression
- Linear Regression
- Saved machine-learning model pipelines
- An interactive prediction form

## Project Structure

```text
COMPE-510-Project/
├── backend/
│   ├── data/
│   ├── models/
│   ├── src/
│   │   ├── app/
│   │   ├── knn_model/
│   │   ├── linear_regression_model/
│   │   └── ml_support/
│   ├── .env
│   ├── pyproject.toml
│   └── uv.lock
└── frontend/
    ├── src/
    ├── package.json
    └── .env.local
```

## Requirements

Install the following tools:

- Python 3.14 or newer
- `uv`
- Bun
- Git

## Clone the Repository

Replace `<repository-url>` with the actual repository URL:

```bash
git clone <repository-url>
cd COMPE-510-Project
```

## Backend Setup

Go into the backend directory:

```bash
cd backend
```

Install the Python dependencies:

```bash
uv sync
```

Create this file:

```text
backend/.env
```

Add:

```env
MODEL_PATH=models/concrete_knn_model.joblib
LINEAR_MODEL_PATH=models/concrete_linear_regression_model.joblib
FRONTEND_ORIGIN=http://localhost:3000
```

The saved model files must exist in:

```text
backend/models/
```

The required files are:

```text
backend/models/concrete_knn_model.joblib
backend/models/concrete_linear_regression_model.joblib
```

If these files are not included in the repository, train the models using the commands in the [Retrain the Models](#retrain-the-models) section.

## Run the Backend

Run this command from the `backend` directory:

```bash
uv run fastapi dev src/app/main.py
```

The backend will be available at:

```text
http://localhost:8000
```

FastAPI interactive documentation is available at:

```text
http://localhost:8000/docs
```

## Run Backend Tests

Run this command from the `backend` directory:

```bash
uv run pytest
```

## Frontend Setup

Open a second terminal and go to the frontend directory:

```bash
cd COMPE-510-Project/frontend
```

Install the frontend dependencies:

```bash
bun install
```

Create this file:

```text
frontend/.env.local
```

Add:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Run the Frontend

Run this command from the `frontend` directory:

```bash
bun run dev
```

The frontend will be available at:

```text
http://localhost:3000
```

Both the backend and frontend must be running for predictions to work.

## Retrain the Models

The dataset is located at:

```text
backend/data/Concrete_Data.xls
```

The training scripts:

1. Load the raw dataset.
2. Inspect the dataset.
3. Remove duplicate rows.
4. Save the cleaned dataset.
5. Separate the input features from the target value.
6. Split the data into training and testing sets.
7. Scale the input features.
8. Train the machine-learning model.
9. Evaluate the model using MAE, RMSE, and R².
10. Save the trained model bundle.

### Train KNN Regression

Run this command from the `backend` directory:

```bash
PYTHONPATH=src uv run python -m knn_model.train_model
```

This creates or updates:

```text
backend/models/concrete_knn_model.joblib
```

### Train Linear Regression

Run this command from the `backend` directory:

```bash
PYTHONPATH=src uv run python -m linear_regression_model.train_model
```

This creates or updates:

```text
backend/models/concrete_linear_regression_model.joblib
```

## Adding a New Machine-Learning Model

### Important Structure

Each machine-learning model should have its own folder inside:

```text
backend/src/
```

For example:

```text
backend/src/
├── knn_model/
├── linear_regression_model/
└── new_model/
```

All files used specifically to train a model should be placed inside that model’s folder.

For example:

```text
backend/src/new_model/
├── __init__.py
├── new_model.py
└── train_model.py
```

The model folder should contain model-specific training code:

- `new_model.py` defines the new model.
- `train_model.py` prepares the data, trains the model, evaluates it, and saves it.

Reuse shared functions from:

```text
backend/src/ml_support/
```

The `ml_support` folder contains reusable functions for:

- Inspecting and cleaning the dataset
- Splitting the dataset
- Scaling the features
- Evaluating the model
- Saving the trained model

Do not create duplicate copies of these support files inside every model folder. Reusing them ensures that all models use the same preprocessing and evaluation procedures.

Every model must use the same eight input features:

```text
Cement
Blast Furnace Slag
Fly Ash
Water
Superplasticizer
Coarse Aggregate
Fine Aggregate
Age
```

The feature order must remain consistent with the order used during training.

Every trained model must be saved inside:

```text
backend/models/
```

For example:

```text
backend/models/concrete_knn_model.joblib
backend/models/concrete_linear_regression_model.joblib
backend/models/concrete_new_model.joblib
```

The saved model must contain:

```python
{
    "model": trained_model,
    "scaler": fitted_scaler,
    "feature_names": feature_names,
    "metrics": metrics,
}
```

The scaler must be fitted using the training data and saved with the model. The backend uses this scaler to transform user input before making a prediction.

### Steps for Adding a New Model

Assume the new model is called `new_model`.

### 1. Create the Model Folder and Files

Create:

```text
backend/src/new_model/
```

Add:

```text
backend/src/new_model/__init__.py
backend/src/new_model/new_model.py
backend/src/new_model/train_model.py
```

Use the existing `knn_model` and `linear_regression_model` folders as examples.

### 2. Create and Save the New Model

Reuse the shared functions from `ml_support`:

```python
from pathlib import Path

from ml_support.prepare_data import prepare_data
from ml_support.scale_data import scale_data
from ml_support.evaluate_model import evaluate_model
from ml_support.save_model import save_model
```

After training and evaluating the model, save it using the existing `save_model()` function:

```python
model_path = (
    Path(__file__).resolve().parents[2]
    / "models"
    / "concrete_new_model.joblib"
)

save_model(
    model=model,
    scaler=scaler,
    feature_names=X_train.columns.tolist(),
    metrics=metrics,
    output_path=model_path,
)
```

The saved file must be placed inside:

```text
backend/models/
```

The resulting model bundle must contain:

```python
{
    "model": trained_model,
    "scaler": fitted_scaler,
    "feature_names": feature_names,
    "metrics": metrics,
}
```

### 3. Update `backend/.env`

Add the new model path:

```env
NEW_MODEL_PATH=models/concrete_new_model.joblib
```

For example:

```env
MODEL_PATH=models/concrete_knn_model.joblib
LINEAR_MODEL_PATH=models/concrete_linear_regression_model.joblib
NEW_MODEL_PATH=models/concrete_new_model.joblib
FRONTEND_ORIGIN=http://localhost:3000
```

### 4. Update `backend/src/app/core/settings.py`

Add the new model path and property to the existing `Settings` class.

Add the field:

```python
new_model_path: str
```

Add the property:

```python
@property
def new_model_file(self) -> Path:
    return BACKEND_DIR / self.new_model_path
```

The existing class should contain the equivalent of:

```python
class Settings(BaseSettings):
    model_path: str
    linear_model_path: str
    new_model_path: str
    frontend_origin: str

    model_config = SettingsConfigDict(
        env_file=BACKEND_DIR / ".env",
        extra="ignore",
    )

    @property
    def model_file(self) -> Path:
        return BACKEND_DIR / self.model_path

    @property
    def linear_model_file(self) -> Path:
        return BACKEND_DIR / self.linear_model_path

    @property
    def new_model_file(self) -> Path:
        return BACKEND_DIR / self.new_model_path
```

Modify the existing class instead of creating a second `Settings` class.

### 5. Update `backend/src/app/services/predict_model.py`

Add the new model to the existing model-path dictionary:

```python
model_paths = {
    "knn": settings.model_file,
    "linear_regression": settings.linear_model_file,
    "new_model": settings.new_model_file,
}
```

The existing model-loading loop should load the new model bundle together with its scaler:

```python
for model_name, model_path in model_paths.items():
    model_bundle = joblib.load(model_path)

    self.models[model_name] = model_bundle["model"]
    self.scalers[model_name] = model_bundle["scaler"]
    self.feature_names[model_name] = model_bundle["feature_names"]
```

The new model name must match the name used in:

- `backend/.env`
- `settings.py`
- `model_paths`
- `concrete.py`
- `ConcreteForm.jsx`

### 6. Update `backend/src/app/schemas/concrete.py`

The project already imports `Literal` and already defines the allowed model names.

Modify the existing `Literal` list by adding the new model name:

```python
model: Literal[
    "knn",
    "linear_regression",
    "new_model",
] = "knn"
```

Do not create a second `PredictionRequest` class. Modify the existing one.

### 7. Update the Frontend Model Selector

Open:

```text
frontend/src/components/used/ConcreteForm.jsx
```

Find the existing `modelOptions` array:

```javascript
const modelOptions = [
  {
    value: "knn",
    label: "KNN Regression",
  },
  {
    value: "linear_regression",
    label: "Linear Regression",
  },
];
```

Add the new model:

```javascript
const modelOptions = [
  {
    value: "knn",
    label: "KNN Regression",
  },
  {
    value: "linear_regression",
    label: "Linear Regression",
  },
  {
    value: "new_model",
    label: "New Model",
  },
];
```

The `value` must match the model name used by the backend:

```text
new_model
```

The `label` is the user-friendly name displayed in the dropdown:

```text
New Model
```

Do not change the selected model’s value into a display name. The backend expects the internal value, while the frontend displays the label.

### 8. Update the Tests

#### Service Test

Add a test function to the existing service test file:

```text
backend/src/app/tests/service/test_predict_service.py
```

The file should already import the model service:

```python
import math

from app.services.predict_model import model_service
```

Add:

```python
def test_new_model_predicts_concrete_strength() -> None:
    input_data = {
        "cement": 540.0,
        "blast_furnace_slag": 0.0,
        "fly_ash": 0.0,
        "water": 162.0,
        "superplasticizer": 2.5,
        "coarse_aggregate": 1040.0,
        "fine_aggregate": 676.0,
        "age": 28,
    }

    prediction = model_service.predict(
        input_data,
        model_name="new_model",
    )

    assert isinstance(prediction, float)
    assert math.isfinite(prediction)
    assert prediction >= 0
```

#### Route Test

Add a test function to the existing route test file:

```text
backend/src/app/tests/route/test_predict_route.py
```

The file should already contain the FastAPI test application and `TestClient`.

Add:

```python
def test_predict_with_new_model() -> None:
    input_data = {
        "model": "new_model",
        "cement": 540.0,
        "blast_furnace_slag": 0.0,
        "fly_ash": 0.0,
        "water": 162.0,
        "superplasticizer": 2.5,
        "coarse_aggregate": 1040.0,
        "fine_aggregate": 676.0,
        "age": 28,
    }

    response = client.post(
        "/predict/concrete",
        json=input_data,
    )

    assert response.status_code == 200

    response_data = response.json()

    assert "predicted_strength_mpa" in response_data
    assert isinstance(
        response_data["predicted_strength_mpa"],
        float,
    )
```

The new model file must exist before running the tests because the model service loads all configured models when the backend starts.

### 9. Train, Test, and Run the Application

From the `backend` directory, train the new model:

```bash
PYTHONPATH=src uv run python -m new_model.train_model
```

Confirm that the model was saved:

```text
backend/models/concrete_new_model.joblib
```

Run all backend tests:

```bash
uv run pytest
```

Start the FastAPI backend:

```bash
uv run fastapi dev src/app/main.py
```

In a second terminal, start the frontend:

```bash
cd COMPE-510-Project/frontend
bun run dev
```

Open:

```text
http://localhost:3000
```

Select the new model from the model dropdown and submit the concrete ingredients.

You can also test the API directly at:

```text
http://localhost:8000/docs
```

Use the `POST /predict/concrete` endpoint and confirm that the new model returns a prediction.

A new model is not fully integrated until its training folder, saved model file, backend configuration, service, schema, frontend selector, and tests have all been updated.

## API Endpoint

The prediction endpoint is:

```text
POST http://localhost:8000/predict/concrete
```

## Example API Request

```json
{
  "model": "knn",
  "cement": 540,
  "blast_furnace_slag": 0,
  "fly_ash": 0,
  "water": 162,
  "superplasticizer": 2.5,
  "coarse_aggregate": 1040,
  "fine_aggregate": 676,
  "age": 28
}
```

## Example API Response

```json
{
  "predicted_strength_mpa": 79.99
}
```

## Input Units

The concrete ingredient values must use:

```text
kg/m³
```

The concrete age must use:

```text
days
```

The predicted compressive strength is returned in:

```text
MPa
```

## Important Notes

- The prediction is a preliminary estimate.
- The application does not replace laboratory concrete testing.
- The model should not be used as the only basis for structural decisions.
- The model does not account for every environmental or durability factor.
- Every model file listed in `backend/.env` must exist before starting the backend.
- If model files are not included in the cloned repository, run the model-training commands before starting the backend.
- Do not commit `.env` or `.env.local` files.
- Do not commit passwords, API keys, or other private information.