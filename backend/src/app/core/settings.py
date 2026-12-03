from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BACKEND_DIR = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    model_path: str
    linear_model_path: str
    gradient_boosting_model_path: str
    gpr_model_path: str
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
    def gradient_boosting_model_file(self) -> Path:
        return BACKEND_DIR / self.gradient_boosting_model_path

    @property
    def gpr_model_file(self) -> Path:
        return BACKEND_DIR / self.gpr_model_path



settings = Settings()
