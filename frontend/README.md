# Concrete Strength Prediction

A machine-learning application that predicts the compressive strength of concrete using ingredient quantities and curing age.

The project contains:

- A Python/FastAPI backend
- A Next.js frontend
- KNN Regression
- Linear Regression
- Saved machine-learning model pipelines
- An interactive prediction form

The prediction is a preliminary estimate and does not replace laboratory concrete testing.

## Project Structure

```text
COMPE-510-Project/
├── backend/
│   ├── data/
│   │   ├── Concrete_Data.xls
│   │   └── Concrete_Data_cleaned.csv
│   ├── models/
│   │   ├── concrete_knn_model.joblib
│   │   └── concrete_linear_regression_model.joblib
│   ├── src/
│   │   ├── app/
│   │   │   ├── core/
│   │   │   ├── routes/
│   │   │   ├── schemas/
│   │   │   ├── services/
│   │   │   └── tests/
│   │   ├── knn_model/
│   │   ├── linear_regression_model/
│   │   └── ml_support/
│   ├── .env
│   ├── pyproject.toml
│   └── uv.lock
└── frontend/
    ├── src/
    │   ├── app/
    │   │   ├── globals.css
    │   │   ├── layout.tsx
    │   │   └── page.tsx
    │   ├── components/
    │   │   ├── ui/
    │   │   └── used/
    │   │       └── ConcreteForm.tsx
    │   └── lib/
    │       └── utils.ts
    ├── .env.local
    ├── bun.lock
    ├── components.json
    ├── package.json
    └── tsconfig.json
```

## Requirements

Install the following tools:

- Python 3.14 or newer
- `uv`
- Bun
- Git

The backend uses Python packages such as:

- FastAPI
- scikit-learn
- pandas
- NumPy
- joblib
- python-calamine
- pytest

The frontend uses:

- Next.js
- React
- TypeScript
- Bun
- Tailwind CSS
- shadcn/ui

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

Install the backend dependencies:

```bash
uv sync
```

The `uv sync` command installs the dependencies listed in `backend/pyproject.toml`, including `scikit-learn`.

If scikit-learn is missing, install it with:

```bash
uv add scikit-learn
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

The model files listed in `backend/.env` must exist in:

```text
backend/models/
```

The required files are:

```text
backend/models/concrete_knn_model.joblib
backend/models/concrete_linear_regression_model.joblib
```

If these model files are not included in the repository, train them using the commands in the [Retrain the Models](#retrain-the-models) section.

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

The project uses TypeScript. If TypeScript dependencies are missing, install them with Bun:

```bash
bun add --dev typescript @types/node @types/react @types/react-dom
```

Do not use `npm install` or `yarn install` for this project. Use Bun because the frontend uses `bun.lock`.

If Next.js creates a `package-lock.json`, remove it:

```bash
rm package-lock.json
```

The frontend should use:

```text
bun.lock
```

not:

```text
package-lock.json
```

## Frontend TypeScript Structure

The frontend uses TypeScript and TypeScript React files:

```text
src/app/page.tsx
src/app/layout.tsx
src/components/used/ConcreteForm.tsx
src/lib/utils.ts
```

React components containing JSX should use the `.tsx` extension.

TypeScript files without JSX should use the `.ts` extension.

The project should contain:

```text
tsconfig.json
```

The project should not need the old JavaScript configuration file:

```text
jsconfig.json
```

The shadcn/ui configuration should contain:

```json
"tsx": true
```

This ensures newly generated shadcn/ui components use `.tsx` files.

## Frontend Environment Variables

Create this file:

```text
frontend/.env.local
```

Add:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

This variable tells the frontend where the FastAPI backend is running.

If the backend uses a different host or port, update this value. For example:

```env
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

The selected model does not need to be added to `.env.local`. The selected model is sent in the request body from the frontend to the backend.

After changing `.env.local`, restart the Next.js development server because environment variables are loaded when Next.js starts.

Do not commit `.env.local` because it contains local configuration.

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

## Build the Frontend

To check TypeScript and create a production build:

```bash
bun run build
```

A successful build should include:

```text
✓ Compiled successfully
✓ Finished TypeScript
✓ Generating static pages
```

## Retrain the Models

The raw dataset is located at:

```text
backend/data/Concrete_Data.xls
```

The training scripts use shared functions from:

```text
backend/src/ml_support/
```

The shared support files include:

- `inspect_data.py`
- `prepare_data.py`
- `scale_data.py`
- `evaluate_model.py`
- `save_model.py`

The training process performs the following steps:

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

Adding a new model requires changes to the model-training code, backend configuration, model service, API schema, frontend selector, and tests.

Assume the new model is called:

```text
new_model
```

### Model Folder Structure

Each model should have its own folder inside:

```text
backend/src/
```

For example:

```text
backend/src/
├── knn_model/
├── linear_regression_model/
├── new_model/
└── ml_support/
```

Create:

```text
backend/src/new_model/
├── __init__.py
├── new_model.py
└── train_model.py
```

Files specific to training the new model should remain inside the new model’s folder.

Reuse shared preprocessing, evaluation, and saving functions from:

```text
backend/src/ml_support/
```

Do not create duplicate copies of the support files inside the new model folder.

### Model Input Requirements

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

### Save the New Model

The new model must be saved inside:

```text
backend/models/
```

For example:

```text
backend/models/concrete_new_model.joblib
```

The training script should reuse the existing `save_model()` function:

```python
from pathlib import Path

from ml_support.evaluate_model import evaluate_model
from ml_support.prepare_data import prepare_data
from ml_support.save_model import save_model
from ml_support.scale_data import scale_data
```

After training and evaluating the new model, save it:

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

The saved model bundle must contain:

```python
{
    "model": trained_model,
    "scaler": fitted_scaler,
    "feature_names": feature_names,
    "metrics": metrics,
}
```

The scaler must be fitted using the training data and saved with the model. The backend uses the saved scaler to transform user input before prediction.

### Update `backend/.env`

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

Every model path listed in `backend/.env` must point to an existing model file before the backend starts.

### Update `backend/src/app/core/settings.py`

Modify the existing `Settings` class.

Add the new model path field:

```python
new_model_path: str
```

Add the corresponding property:

```python
@property
def new_model_file(self) -> Path:
    return BACKEND_DIR / self.new_model_path
```

The existing class should contain equivalent settings for all models:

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

Modify the existing `Settings` class instead of creating a second settings class.

### Update `backend/src/app/services/predict_model.py`

Add the new model to the existing model-path dictionary:

```python
model_paths = {
    "knn": settings.model_file,
    "linear_regression": settings.linear_model_file,
    "new_model": settings.new_model_file,
}
```

The model service should load the model bundle, scaler, and feature names:

```python
for model_name, model_path in model_paths.items():
    model_bundle = joblib.load(model_path)

    self.models[model_name] = model_bundle["model"]
    self.scalers[model_name] = model_bundle["scaler"]
    self.feature_names[model_name] = model_bundle["feature_names"]
```

The model name must match in:

- `backend/.env`
- `settings.py`
- `model_paths`
- `concrete.py`
- `ConcreteForm.tsx`

### Update `backend/src/app/schemas/concrete.py`

The existing `PredictionRequest` schema already defines the allowed model names.

Modify its existing `Literal` list:

```python
model: Literal[
    "knn",
    "linear_regression",
    "new_model",
] = "knn"
```

Do not create a second `PredictionRequest` class.

### Update `frontend/src/components/used/ConcreteForm.tsx`

The frontend uses TypeScript types based on the Zod schema.

Add the new model to the existing schema:

```tsx
model: z.enum([
  "knn",
  "linear_regression",
  "new_model",
]),
```

The existing model type can continue to be derived from the schema:

```tsx
type FormValues = z.infer<typeof formSchema>;
type ModelName = FormValues["model"];
```

Add the new model to the existing `modelOptions` array:

```tsx
const modelOptions: ModelOption[] = [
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

The `value` must match the backend model name:

```text
new_model
```

The `label` is the user-friendly name displayed in the dropdown:

```text
New Model
```

The frontend sends the `value` to the backend and displays the `label` to the user.

### Update the Tests

#### Service Test

Add a test to the existing service test file:

```text
backend/src/app/tests/service/test_predict_service.py
```

```python
import math

from app.services.predict_model import model_service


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

Add a test to the existing route test file:

```text
backend/src/app/tests/route/test_predict_route.py
```

The file should already contain the FastAPI test application and `TestClient`.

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

### Train, Test, and Run the New Model

From the `backend` directory, train the new model:

```bash
PYTHONPATH=src uv run python -m new_model.train_model
```

Confirm that the model was saved:

```text
backend/models/concrete_new_model.joblib
```

Run the backend tests:

```bash
uv run pytest
```

Start the backend:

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

You can also test the API at:

```text
http://localhost:8000/docs
```

A new model is not fully integrated until the following are updated:

- Model-specific training folder
- Saved model file
- `backend/.env`
- Backend settings
- Model service
- Backend schema
- Frontend TypeScript form
- Backend tests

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
- Create `backend/.env` and `frontend/.env.local` manually after cloning.
- Do not commit `.env` or `.env.local`.
- Do not commit `node_modules`.
- Do not commit `package-lock.json`; use `bun.lock`.
- Use Bun for frontend dependency installation and scripts.
- Use `uv` for backend dependency installation and scripts.
- Restart the Next.js server after changing `.env.local`.
- Both the FastAPI backend and Next.js frontend must be running for predictions to work.