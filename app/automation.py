from __future__ import annotations

import time
from pathlib import Path

import pandas as pd

from app.config import PRODUCTS_CSV, Settings

REQUIRED_COLUMNS = {
    "codigo",
    "marca",
    "tipo",
    "categoria",
    "preco_unitario",
    "custo",
    "obs",
}


def load_products(csv_path: Path = PRODUCTS_CSV) -> pd.DataFrame:
    """Carrega e valida a base de produtos usada na automação."""
    if not csv_path.exists():
        raise FileNotFoundError(f"Arquivo de produtos não encontrado: {csv_path}")

    products = pd.read_csv(csv_path)
    missing_columns = REQUIRED_COLUMNS.difference(products.columns)
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise ValueError(f"Colunas obrigatórias ausentes no CSV: {missing}")

    return products


def print_dry_run(products: pd.DataFrame) -> None:
    """Exibe uma validação segura sem controlar mouse ou teclado."""
    print("Validação concluída com sucesso.")
    print(f"Produtos encontrados: {len(products)}")
    print(f"Colunas: {', '.join(products.columns)}")
    print("\nAmostra:")
    print(products.head(5).to_string(index=False))


def run_automation(products: pd.DataFrame, settings: Settings) -> None:
    """Executa o cadastro automatizado dos produtos via PyAutoGUI."""
    settings.validate_credentials()

    # Importação tardia permite usar --dry-run em ambientes sem interface gráfica.
    import pyautogui

    pyautogui.FAILSAFE = True
    pyautogui.PAUSE = settings.pyautogui_pause

    # Abre o Chrome e acessa a página de login.
    pyautogui.press("win")
    pyautogui.write("chrome")
    pyautogui.press("enter")
    time.sleep(settings.browser_wait_seconds)

    pyautogui.hotkey("ctrl", "l")
    pyautogui.write(settings.login_url)
    pyautogui.press("enter")
    time.sleep(settings.browser_wait_seconds)

    # Efetua login. As coordenadas podem variar conforme monitor/resolução.
    pyautogui.click(x=settings.login_email_x, y=settings.login_email_y)
    pyautogui.write(settings.email)
    pyautogui.press("tab")
    pyautogui.write(settings.password)
    pyautogui.click(x=settings.login_button_x, y=settings.login_button_y)
    time.sleep(settings.login_wait_seconds)

    for _, product in products.iterrows():
        pyautogui.click(x=settings.product_code_x, y=settings.product_code_y)
        pyautogui.write(str(product["codigo"]))
        pyautogui.press("tab")
        pyautogui.write(str(product["marca"]))
        pyautogui.press("tab")
        pyautogui.write(str(product["tipo"]))
        pyautogui.press("tab")
        pyautogui.write(str(product["categoria"]))
        pyautogui.press("tab")
        pyautogui.write(str(product["preco_unitario"]))
        pyautogui.press("tab")
        pyautogui.write(str(product["custo"]))
        pyautogui.press("tab")

        observation = product["obs"]
        if pd.notna(observation):
            pyautogui.write(str(observation))

        pyautogui.press("tab")
        pyautogui.press("enter")
        pyautogui.scroll(5000)
