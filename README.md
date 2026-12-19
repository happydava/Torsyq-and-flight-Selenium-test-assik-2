# Torsyq_Selenium_Assignment2

Автотесты на Selenium WebDriver (Python и pytest). Тестируем сайт https://torsyq.kz,
а бронирование билета делаем на учебном сайте https://blazedemo.com.

## Какие тесты есть

| Файл | Что проверяет |
|---|---|
| `tests/test_search.py` | поиск товара «Говядина» и поиск того, чего нет |
| `tests/test_login_logout.py` | вход админом, выход, вход с неверным паролем |
| `tests/test_flight_booking.py` | покупка билета на blazedemo.com, проверка заголовка на 4 страницах |
| `tests/conftest.py` | открывает и закрывает Chrome, общие настройки |

## Какие локаторы использованы
- Простые: `By.ID`, `By.NAME`, `By.CLASS_NAME`, `By.TAG_NAME`.
- CSS-селекторы: `input.btn-primary`, `table.table`, `form button[type='submit']`, `button.app-header__avatar-action`.
- XPath: кнопки «Choose This Flight» и «Purchase Flight», ссылка на товар в результатах, текст «Ничего не найдено», кнопки «Войти» и «Выйти».


```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env
```

Откройте файл `.env` и впишите `ADMIN_EMAIL` и `ADMIN_PASSWORD`. Потом:

```bash
.venv/bin/python -m pytest
```

Откроется окно Chrome, и тесты пройдут один за другим. Окно должно быть видимым:
в режиме headless (без окна) torsyq.kz не открывается.
Без заполненного `.env` тесты входа пропускаются, остальные работают.
