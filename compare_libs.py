"""Скрипт порівняльного аналізу бібліотек Python для Завдання 1."""

from __future__ import annotations

from pathlib import Path
import pandas as pd


def build_comparison_table(output_csv: Path) -> pd.DataFrame:
    rows = [
        {
            "library": "pandas",
            "domain": "Табличні дані, ETL, агрегація",
            "ease_of_use": 9,
            "performance": 8,
            "visualization_clarity": 5,
            "notes": "Базовий стандарт для CSV/Excel/JSON та групувань",
        },
        {
            "library": "numpy",
            "domain": "Векторні обчислення, статистика",
            "ease_of_use": 8,
            "performance": 10,
            "visualization_clarity": 3,
            "notes": "Висока швидкість числових операцій над масивами",
        },
        {
            "library": "matplotlib",
            "domain": "2D-візуалізація та експорт графіків",
            "ease_of_use": 7,
            "performance": 8,
            "visualization_clarity": 9,
            "notes": "Гнучке налаштування осей, легенд, сітки та PNG/SVG",
        },
        {
            "library": "nltk",
            "domain": "NLP, токенізація, стемінг, лематизація",
            "ease_of_use": 7,
            "performance": 6,
            "visualization_clarity": 4,
            "notes": "Класичний набір інструментів для аналізу текстів",
        },
    ]
    df = pd.DataFrame(rows)
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_csv, index=False, encoding="utf-8-sig")
    return df


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "libraries_comparison.csv"
    table = build_comparison_table(out)
    print(table.to_string(index=False))
