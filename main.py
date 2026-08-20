from __future__ import annotations

import argparse

from app.automation import load_products, print_dry_run, run_automation
from app.config import Settings


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Automação de cadastro de produtos com PyAutoGUI."
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Valida o CSV sem controlar mouse, teclado ou navegador.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    try:
        products = load_products()

        if args.dry_run:
            print_dry_run(products)
            return

        settings = Settings.from_env()
        run_automation(products, settings)
    except (FileNotFoundError, ValueError, RuntimeError) as exc:
        raise SystemExit(f"Erro: {exc}") from exc


if __name__ == "__main__":
    main()
