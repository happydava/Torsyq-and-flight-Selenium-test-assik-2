"""Тест 3. Бронирование билета на учебном сайте blazedemo.com

Выбираем маршрут и рейс, вводим данные пассажира и карты, покупаем билет.
На каждой странице проверяем заголовок вкладки (title checkpoint).
Данные вымышленные. Сайт учебный, настоящей покупки не будет.
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

BLAZE_URL = "https://blazedemo.com"


def test_book_flight(driver, wait):
    # --- Шаг 1. Главная страница: выбираем маршрут ---
    driver.get(BLAZE_URL)
    assert driver.title == "BlazeDemo"  # title checkpoint 1

    # Простой локатор: по name. Select нужен, чтобы выбрать пункт в выпадающем списке
    Select(driver.find_element(By.NAME, "fromPort")).select_by_visible_text("Boston")
    Select(driver.find_element(By.NAME, "toPort")).select_by_visible_text("London")

    # CSS-селектор: кнопка «Find Flights»
    driver.find_element(By.CSS_SELECTOR, "input.btn-primary").click()

    # --- Шаг 2. Список рейсов ---
    wait.until(EC.title_is("BlazeDemo - reserve"))  # title checkpoint 2
    heading = driver.find_element(By.TAG_NAME, "h3").text
    assert "Boston" in heading and "London" in heading

    # XPath: кнопка «Choose This Flight» в первой строке таблицы
    driver.find_element(By.XPATH, "(//table//input[@value='Choose This Flight'])[1]").click()

    # --- Шаг 3. Данные пассажира и карты ---
    wait.until(EC.title_is("BlazeDemo Purchase"))  # title checkpoint 3

    driver.find_element(By.ID, "inputName").send_keys("Test User")
    driver.find_element(By.ID, "address").send_keys("123 Test Street")
    driver.find_element(By.ID, "city").send_keys("Almaty")
    driver.find_element(By.ID, "state").send_keys("Almaty")
    driver.find_element(By.ID, "zipCode").send_keys("050000")
    Select(driver.find_element(By.ID, "cardType")).select_by_value("visa")
    driver.find_element(By.ID, "creditCardNumber").send_keys("4111111111111111")  # тестовый номер карты
    driver.find_element(By.ID, "nameOnCard").send_keys("Test User")

    # XPath: кнопка «Purchase Flight»
    driver.find_element(By.XPATH, "//input[@value='Purchase Flight']").click()

    # --- Шаг 4. Подтверждение ---
    wait.until(EC.title_is("BlazeDemo Confirmation"))  # title checkpoint 4
    thanks = wait.until(EC.visibility_of_element_located((By.TAG_NAME, "h1")))
    assert "Thank you for your purchase" in thanks.text

    # CSS-селектор: в таблице заказа должен быть статус
    order_table = driver.find_element(By.CSS_SELECTOR, "table.table").text
    assert "PendingCapture" in order_table
