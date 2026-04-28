"""Програма 1. Створення CSV-файлу зі 500 працівниками."""
from __future__ import annotations

import csv
import random
from datetime import date

from faker import Faker

from utils import (
    CSV_COLUMNS,
    CSV_FILE,
    FEMALE_PATRONYMICS,
    MALE_PATRONYMICS,
    POSITIONS,
    prepare_folders,
    safe_date_to_string,
)

RECORDS_COUNT = 500
FEMALE_COUNT = int(RECORDS_COUNT * 0.40)
MALE_COUNT = RECORDS_COUNT - FEMALE_COUNT

fake = Faker(locale="uk_UA")


def get_name_by_gender(gender: str) -> tuple[str, str, str]:
    """Генерує прізвище, ім'я та по батькові відповідно до статі."""
    if gender == "жіноча":
        surname = fake.last_name_female()
        name = fake.first_name_female()
        patronymic = random.choice(FEMALE_PATRONYMICS)
    else:
        surname = fake.last_name_male()
        name = fake.first_name_male()
        patronymic = random.choice(MALE_PATRONYMICS)
    return surname, name, patronymic


def generate_employee(gender: str) -> dict[str, str]:
    """Генерує один запис про працівника."""
    surname, name, patronymic = get_name_by_gender(gender)
    birth_date = fake.date_between_dates(
        date_start=date(1946, 1, 1),
        date_end=date(2011, 12, 31),
    )

    return {
        "Прізвище": surname,
        "Ім’я": name,
        "По батькові": patronymic,
        "Стать": gender,
        "Дата народження": safe_date_to_string(birth_date),
        "Посада": random.choice(POSITIONS),
        "Місто проживання": fake.city(),
        "Адреса проживання": fake.address().replace("\n", ", "),
        "Телефон": fake.phone_number(),
        "Email": fake.email(),
    }


def main() -> None:
    prepare_folders()

    genders = ["жіноча"] * FEMALE_COUNT + ["чоловіча"] * MALE_COUNT
    random.shuffle(genders)
    employees = [generate_employee(gender) for gender in genders]

    with CSV_FILE.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=CSV_COLUMNS, delimiter=";")
        writer.writeheader()
        writer.writerows(employees)

    print("Ok")
    print(f"CSV-файл створено: {CSV_FILE}")
    print(f"Кількість записів: {len(employees)}")
    print(f"Жіночої статі: {FEMALE_COUNT}")
    print(f"Чоловічої статі: {MALE_COUNT}")


if __name__ == "__main__":
    main()
