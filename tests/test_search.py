"""Тест 1. Поиск товара на torsyq.kz.

Вводим «Говядина» в строку поиска, жмём Enter и проверяем, что товар нашёлся.
"""
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

QUERY = "Говядина"


def type_query(driver, wait, text):
    """Вводит текст в строку поиска и возвращает это поле.

    Сайт загружается в два этапа: сначала приходит страница, и только потом
    начинают работать кнопки. Если ввести текст слишком рано, сайт его не заметит.
    Поэтому после ввода ждём кнопку «Все результаты поиска». Если её нет,
    обновляем страницу и пробуем снова (до 4 раз).
    """
    for _ in range(4):
        # Простой локатор: по имени класса
        box = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "search__input")))
        box.click()
        box.clear()
        box.send_keys(text)
        try:
            WebDriverWait(driver, 4).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, ".search-panel__all"))
            )
            return box
        except TimeoutException:
            driver.refresh()
    raise AssertionError("Сайт не принял запрос в строке поиска")


def test_search_finds_product(driver, wait, base_url):
    driver.get(f"{base_url}/main?lang=ru")

    # Проверка заголовка (1): главная страница
    wait.until(EC.title_contains("Torsyq.kz"))

    search_box = type_query(driver, wait, QUERY)

    # CSS-селектор: в подсказках появляется название товара
    suggestion = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".search-panel__product-name"))
    )
    assert QUERY.lower() in suggestion.text.lower()

    search_box.send_keys(Keys.ENTER)

    # Проверка заголовка (2): открылась страница результатов
    wait.until(EC.url_contains("/products/search"))
    wait.until(EC.title_contains("Результаты поиска"))
    assert "Torsyq.kz" in driver.title

    # XPath: ссылка на товар с нужным названием
    product = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, f"//a[contains(@href,'/products/') and contains(., '{QUERY}')]")
        )
    )
    assert QUERY.lower() in product.text.lower()


def test_search_nothing_found(driver, wait, base_url):
    """Ищем товар, которого нет. Сайт должен написать «Ничего не найдено»."""
    driver.get(f"{base_url}/main?lang=ru")
    search_box = type_query(driver, wait, "qwertyzzz123")
    search_box.send_keys(Keys.ENTER)

    wait.until(EC.url_contains("/products/search"))
    message = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//*[contains(text(),'Ничего не найдено')]"))
    )
    assert message.is_displayed()
