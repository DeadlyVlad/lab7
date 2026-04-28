"""Програма 2. Створення XLSX-файлу з аркушами за віковими категоріями."""
from __future__ import annotations

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, Side
from openpyxl.utils import get_column_letter

from utils import (
    AGE_CATEGORIES,
    CATEGORY_COLUMNS,
    CSV_COLUMNS,
    CSV_FILE,
    XLSX_FILE,
    age_category,
    calculate_age,
    prepare_folders,
)


def setup_sheet_style(ws) -> None:
    """Оформлює аркуш XLSX: ширина, межі, жирний заголовок."""
    thin = Side(style="thin")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    for row in ws.iter_rows():
        for cell in row:
            cell.border = border
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            if cell.row == 1:
                cell.font = Font(bold=True)

    for column_cells in ws.columns:
        max_length = 0
        column_letter = get_column_letter(column_cells[0].column)
        for cell in column_cells:
            value = "" if cell.value is None else str(cell.value)
            max_length = max(max_length, len(value))
        ws.column_dimensions[column_letter].width = min(max_length + 3, 35)


def append_dataframe(ws, df: pd.DataFrame) -> None:
    """Записує DataFrame на аркуш openpyxl."""
    ws.append(list(df.columns))
    for _, row in df.iterrows():
        ws.append(list(row))
    setup_sheet_style(ws)


def make_category_dataframe(df: pd.DataFrame, category_name: str) -> pd.DataFrame:
    """Формує таблицю для окремої вікової категорії."""
    filtered = df[df["Вікова категорія"] == category_name].copy()
    result = filtered[["Прізвище", "Ім’я", "По батькові", "Дата народження", "Вік"]].copy()
    result.insert(0, "№", range(1, len(result) + 1))
    return result[CATEGORY_COLUMNS]


def main() -> None:
    prepare_folders()

    try:
        df = pd.read_csv(CSV_FILE, sep=";", encoding="utf-8-sig")
    except Exception:
        print("Файл CSV відсутній або його неможливо відкрити.")
        return

    try:
        df = df[CSV_COLUMNS].copy()
        df["Вік"] = df["Дата народження"].apply(calculate_age)
        df["Вікова категорія"] = df["Вік"].apply(age_category)

        wb = Workbook()
        ws_all = wb.active
        ws_all.title = "all"
        append_dataframe(ws_all, df[CSV_COLUMNS])

        for category_name in AGE_CATEGORIES:
            ws = wb.create_sheet(title=category_name)
            category_df = make_category_dataframe(df, category_name)
            append_dataframe(ws, category_df)

        wb.save(XLSX_FILE)
        print("Ok")
        print(f"XLSX-файл створено: {XLSX_FILE}")
    except Exception as error:
        print("Неможливо створити XLSX файл.")
        print(error)


if __name__ == "__main__":
    main()
