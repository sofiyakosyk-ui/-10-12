"""Точка входу для запуску програми аналізу продажів (Лабораторна робота №2)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from src.analyzer import SalesAnalyzer
from src.data_loader import DataLoadError, SalesDataLoader
from src.reporter import ReportGenerator


def load_config(config_path: Path) -> dict[str, Any]:
    if not config_path.exists():
        raise FileNotFoundError(f"Конфігураційний файл не знайдено: {config_path}")
    with config_path.open("r", encoding="utf-8") as f:
        return json.load(f)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Аналіз та візуалізація даних продажів")
    parser.add_argument("--config", type=Path, default=Path("config.json"), help="Шлях до JSON-конфігурації")
    parser.add_argument("--input", type=Path, default=None, help="Перевизначити вхідний CSV-файл")
    parser.add_argument("--output", type=Path, default=None, help="Перевизначити директорію результатів")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        config = load_config(args.config)
        input_csv = args.input or Path(config["input_csv"])
        output_dir = args.output or Path(config["output_dir"])

        print(f"[1/4] Завантаження та очищення даних із {input_csv}...")
        loader = SalesDataLoader(config)
        df = loader.load_csv(input_csv)
        loader.export_json(output_dir / "cleaned_sales.json")

        print("[2/4] Обчислення KPI та агрегація даних...")
        analyzer = SalesAnalyzer(df, config)
        kpis = analyzer.compute_kpis()
        region_df = analyzer.by_region()
        month_df = analyzer.by_month()

        print("[3/4] Побудова графіків...")
        charts = analyzer.plot_all(output_dir)

        print("[4/4] Збереження звітів (CSV, TXT, HTML)...")
        reporter = ReportGenerator(config)
        reporter.save_tables_csv(output_dir, region_df, month_df)
        reporter.save_txt_summary(output_dir, kpis, region_df)
        reporter.save_html_report(output_dir, kpis, region_df, charts)

        print("\nГотово! Підсумкові показники:")
        print(f"  - Кількість замовлень: {kpis['orders_count']}")
        print(f"  - Загальна виручка:   {kpis['total_revenue']:,.2f} грн")
        print(f"  - Середній чек:       {kpis['mean_order_value']:,.2f} грн")
        return 0
    except (DataLoadError, FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
        print(f"Помилка: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
