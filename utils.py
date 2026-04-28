"""Допоміжні функції для лабораторної роботи Employees."""
from __future__ import annotations

from datetime import date, datetime
from pathlib import Path
from typing import Dict, List

PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / "data"
DIAGRAMS_DIR = PROJECT_DIR / "diagrams"
CSV_FILE = DATA_DIR / "employees.csv"
XLSX_FILE = DATA_DIR / "employees.xlsx"

CSV_COLUMNS = [
    "Прізвище",
    "Ім’я",
    "По батькові",
    "Стать",
    "Дата народження",
    "Посада",
    "Місто проживання",
    "Адреса проживання",
    "Телефон",
    "Email",
]

CATEGORY_COLUMNS = [
    "№",
    "Прізвище",
    "Ім’я",
    "По батькові",
    "Дата народження",
    "Вік",
]

MALE_PATRONYMICS: List[str] = [
    "Олександрович", "Андрійович", "Богданович", "Васильович", "Вікторович",
    "Володимирович", "Дмитрович", "Євгенович", "Іванович", "Ігорович",
    "Костянтинович", "Максимович", "Миколайович", "Олегович", "Павлович",
    "Петрович", "Романович", "Сергійович", "Степанович", "Юрійович",
]

FEMALE_PATRONYMICS: List[str] = [
    "Олександрівна", "Андріївна", "Богданівна", "Василівна", "Вікторівна",
    "Володимирівна", "Дмитрівна", "Євгенівна", "Іванівна", "Ігорівна",
    "Костянтинівна", "Максимівна", "Миколаївна", "Олегівна", "Павлівна",
    "Петрівна", "Романівна", "Сергіївна", "Степанівна", "Юріївна",
]

POSITIONS: List[str] = [
    "Менеджер", "Бухгалтер", "Економіст", "Інженер", "Аналітик",
    "Програміст", "Юрист", "Маркетолог", "Дизайнер", "Адміністратор",
    "Керівник відділу", "Оператор", "Логіст", "Фахівець з кадрів", "Консультант",
]

AGE_CATEGORIES = ["younger_18", "18-45", "45-70", "older_70"]


def prepare_folders() -> None:
    """Створює папки для даних та діаграм, якщо їх ще немає."""
    DATA_DIR.mkdir(exist_ok=True)
    DIAGRAMS_DIR.mkdir(exist_ok=True)


def calculate_age(birth_date: str | date, today: date | None = None) -> int:
    """Повертає кількість повних років на поточну дату."""
    if today is None:
        today = date.today()

    if isinstance(birth_date, str):
        birth_date = datetime.strptime(birth_date, "%Y-%m-%d").date()

    age = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    return age


def age_category(age: int) -> str:
    """Визначає вікову категорію працівника."""
    if age < 18:
        return "younger_18"
    if age <= 45:
        return "18-45"
    if age <= 70:
        return "45-70"
    return "older_70"


def safe_date_to_string(value: date | str) -> str:
    """Перетворює дату у формат YYYY-MM-DD."""
    if isinstance(value, date):
        return value.strftime("%Y-%m-%d")
    return str(value)
