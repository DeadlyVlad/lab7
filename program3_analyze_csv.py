"""Програма 3. Аналіз CSV-файлу та побудова діаграм."""
from __future__ import annotations

import os
from pathlib import Path

# Потрібно для коректної роботи matplotlib у різних середовищах.
os.environ.setdefault("MPLCONFIGDIR", str(Path(__file__).resolve().parent / ".matplotlib"))

import matplotlib.pyplot as plt
import pandas as pd

from utils import (
    AGE_CATEGORIES,
    CSV_FILE,
    DIAGRAMS_DIR,
    age_category,
    calculate_age,
    prepare_folders,
)


def save_bar_chart(data: pd.Series, title: str, xlabel: str, ylabel: str, filename: str) -> None:
    """Будує та зберігає стовпчикову діаграму."""
    plt.figure(figsize=(8, 5))
    data.plot(kind="bar")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=0)
    plt.tight_layout()
    path = DIAGRAMS_DIR / filename
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"Діаграму збережено: {path}")


def save_grouped_gender_age_chart(df: pd.DataFrame) -> None:
    """Будує діаграму кількості жінок і чоловіків у кожній віковій категорії."""
    grouped = pd.crosstab(df["Вікова категорія"], df["Стать"]).reindex(AGE_CATEGORIES, fill_value=0)

    plt.figure(figsize=(9, 5))
    grouped.plot(kind="bar")
    plt.title("Кількість працівників за статтю у вікових категоріях")
    plt.xlabel("Вікова категорія")
    plt.ylabel("Кількість")
    plt.xticks(rotation=0)
    plt.tight_layout()
    path = DIAGRAMS_DIR / "gender_by_age_category.png"
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"Діаграму збережено: {path}")


def print_series(title: str, series: pd.Series) -> None:
    """Виводить результати підрахунків у консоль."""
    print(f"\n{title}")
    for index, value in series.items():
        print(f"{index}: {value}")


def main() -> None:
    prepare_folders()

    try:
        df = pd.read_csv(CSV_FILE, sep=";", encoding="utf-8-sig")
    except Exception:
        print("Файл CSV відсутній або його неможливо відкрити.")
        return

    print("Ok")

    df["Вік"] = df["Дата народження"].apply(calculate_age)
    df["Вікова категорія"] = df["Вік"].apply(age_category)

    gender_counts = df["Стать"].value_counts().reindex(["жіноча", "чоловіча"], fill_value=0)
    print_series("Кількість працівників за статтю:", gender_counts)
    save_bar_chart(
        gender_counts,
        "Кількість працівників за статтю",
        "Стать",
        "Кількість",
        "gender_counts.png",
    )

    age_counts = df["Вікова категорія"].value_counts().reindex(AGE_CATEGORIES, fill_value=0)
    print_series("Кількість працівників за віковими категоріями:", age_counts)
    save_bar_chart(
        age_counts,
        "Кількість працівників за віковими категоріями",
        "Вікова категорія",
        "Кількість",
        "age_category_counts.png",
    )

    gender_age_counts = pd.crosstab(df["Вікова категорія"], df["Стать"]).reindex(AGE_CATEGORIES, fill_value=0)
    print("\nКількість працівників жіночої та чоловічої статі кожної вікової категорії:")
    print(gender_age_counts)
    save_grouped_gender_age_chart(df)


if __name__ == "__main__":
    main()
