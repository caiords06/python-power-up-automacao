from __future__ import annotations

from dataclasses import dataclass
from os import getenv
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
PRODUCTS_CSV = DATA_DIR / "produtos.csv"
ENV_FILE = BASE_DIR / ".env"

load_dotenv(ENV_FILE)


def _env_int(name: str, default: int) -> int:
    value = getenv(name)
    return int(value) if value not in (None, "") else default


def _env_float(name: str, default: float) -> float:
    value = getenv(name)
    return float(value) if value not in (None, "") else default


@dataclass(frozen=True)
class Settings:
    """Configurações da automação carregadas por variáveis de ambiente."""

    login_url: str
    email: str
    password: str
    pyautogui_pause: float
    browser_wait_seconds: float
    login_wait_seconds: float
    login_email_x: int
    login_email_y: int
    login_button_x: int
    login_button_y: int
    product_code_x: int
    product_code_y: int

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            login_url=getenv(
                "PYTHON_POWERUP_LOGIN_URL",
                "https://dlp.hashtagtreinamentos.com/python/intensivao/login",
            ),
            email=getenv("PYTHON_POWERUP_EMAIL", ""),
            password=getenv("PYTHON_POWERUP_PASSWORD", ""),
            pyautogui_pause=_env_float("PYAUTOGUI_PAUSE", 0.5),
            browser_wait_seconds=_env_float("BROWSER_WAIT_SECONDS", 3.0),
            login_wait_seconds=_env_float("LOGIN_WAIT_SECONDS", 3.0),
            login_email_x=_env_int("LOGIN_EMAIL_X", -955),
            login_email_y=_env_int("LOGIN_EMAIL_Y", 442),
            login_button_x=_env_int("LOGIN_BUTTON_X", -730),
            login_button_y=_env_int("LOGIN_BUTTON_Y", 595),
            product_code_x=_env_int("PRODUCT_CODE_X", -963),
            product_code_y=_env_int("PRODUCT_CODE_Y", 325),
        )

    def validate_credentials(self) -> None:
        if not self.email or not self.password:
            raise RuntimeError(
                "Credenciais ausentes. Defina PYTHON_POWERUP_EMAIL e "
                "PYTHON_POWERUP_PASSWORD no arquivo .env antes de executar a automação."
            )
