# Employees — лабораторна робота з Python

Проєкт складається з трьох програм:

1. `program1_create_csv.py` — створює CSV-файл `data/employees.csv` з 500 записами.
2. `program2_create_xlsx.py` — створює XLSX-файл `data/employees.xlsx` з аркушами `all`, `younger_18`, `18-45`, `45-70`, `older_70`.
3. `program3_analyze_csv.py` — зчитує CSV, рахує працівників за статтю та віковими категоріями, створює діаграми у папці `diagrams`.

## Створення віртуального оточення

```powershell
py -3.11 -m venv Бредак
.\Бредак\Scripts\activate
```

## Встановлення залежностей

```powershell
pip install -r requirements.txt
```

За вимогою завдання також можна створити файл залежностей командою:

```powershell
pip freeze > requirments.txt
```

## Запуск програм

```powershell
python program1_create_csv.py
python program2_create_xlsx.py
python program3_analyze_csv.py
```

## Завантаження на GitHub

```powershell
git init
git add .
git commit -m "Employees lab"
git branch -M main
git remote add origin https://github.com/DeadlyVlad/lab6.git
git push -u origin main
```

Якщо репозиторій уже не порожній:

```powershell
git pull origin main --rebase
git push origin main
```
