"""Общие настройки для всех тестов: открыть Chrome перед тестом и закрыть после."""
import os

import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

load_dotenv()  # берёт логин и пароль из файла .env

BASE_URL = os.getenv("BASE_URL", "https://torsyq.kz").rstrip("/")


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1440,900")
    # Окно видимое: в режиме headless (без окна) torsyq.kz не открывается.
    drv = webdriver.Chrome(options=options)
    yield drv
    drv.quit()


@pytest.fixture
def wait(driver):
    """Ждём появления элемента, но не дольше 15 секунд."""
    return WebDriverWait(driver, 15)


@pytest.fixture
def base_url():
    return BASE_URL


def wait_until_app_ready(driver):
    """Ждём, пока сайт загрузится полностью.

    Сначала приходит готовая страница, а кнопки начинают работать чуть позже.
    Проверяем так: кликаем в строку поиска. Если открылась панель, сайт готов.
    Если нет, пробуем ещё раз (до 5 раз).
    """
    for _ in range(5):
        box = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.CLASS_NAME, "search__input"))
        )
        box.click()
        try:
            WebDriverWait(driver, 3).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, ".search-panel"))
            )
            box.send_keys("\ue00c")  # Esc закрывает панель
            return
        except TimeoutException:
            continue
    raise AssertionError("Сайт не загрузился до конца")
