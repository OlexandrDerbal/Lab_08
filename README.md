# Лабораторна робота №7. Робота з базами даних у Python

Варіант 3 — інтернет-магазин. Дербаль Олександр, ФеП-33.

## Перший запуск у Windows

Розпакуйте архів і відкрийте cmd у папці Lab_07 поряд з alembic.ini.
Використовуйте Python 3.12 із SQLite 3.35 або новішою (RETURNING та DROP COLUMN).

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -e ".[dev]"
alembic upgrade head
store-db seed
store-db list
```

Для наступного запуску достатньо активувати середовище і виконати store-db list.
Робоча база shop.sqlite3 зберігає зміни. Початкові дані додаються один раз у порожню БД.
Готовий приклад можна переглянути командою store-db --db examples/shop-demo.db list.
Перед змінами працюйте з копією прикладу.

## Сценарій із початковими даними

```bat
store-db demo
store-db find --name МИШ
store-db find --category Аудіо
store-db buy 1 2
store-db buy 1 3
store-db get 1
store-db list
```

demo створює, читає, змінює і видаляє тимчасовий товар, потім скасовує транзакцію.
Перша покупка залишає 2 миші, друга завершується з кодом 1 через нестачу.
Вартість запасів змінюється з 5912,00 до 5011,00 грн.

## Зміни каталогу

```bat
store-db category Спорт
store-db add Ролики 4 970.00 4 --description Сині
store-db get 7
store-db update 7 930.50 5
store-db delete 7
```

Підставте фактичні коди категорії та товару, якщо вони відрізняються.
Ціна вводиться у гривнях через крапку, у БД зберігається в копійках.
Категорії та товари пов’язані через products.category_id. Видалення категорії з товарами заборонено.

## Код і перевірки

У src/store_db розміщено підключення (database.py), моделі (models.py),
репозиторії (repositories.py), пошук sqlite3 (queries.py), покупку (services.py)
та консоль (main.py). Міграція 001 створює каталог, 002 додає description.
На тестовій копії можна виконати alembic downgrade 001, потім alembic upgrade head.
Під час відкату вміст description втрачається.

```bat
alembic current
alembic check
pytest -v tests/integration/test_database.py
pytest -v --cov=src --cov-branch
python -m mypy src
```

Тести створюють окремі SQLite-файли у tmp_path. Збережені матеріали в reports та
[попередня інструкція](docs/Lab_06.md) стосуються роботи №6.
