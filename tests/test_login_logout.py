"""Тест 2. Вход и выход на torsyq.kz.

Логин и пароль лежат в файле .env, в коде их нет.
Тест только входит и выходит, ничего на сайте не меняет.
"""
import os

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from conftest import wait_until_app_ready

EMAIL = os.getenv("ADMIN_EMAIL")
PASSWORD = os.getenv("ADMIN_PASSWORD")

pytestmark = pytest.mark.skipif(
    not (EMAIL and PASSWORD), reason="Заполните ADMIN_EMAIL и ADMIN_PASSWORD в файле .env"
)

# CSS-селектор: кнопка профиля (аватар) в шапке (её видно только после входа)
PROFILE_BUTTON = (By.CSS_SELECTOR, "button.app-header__avatar-action")

# XPath: кнопка «Войти» в шапке (её видно, только пока мы не вошли)
LOGIN_BUTTON = (By.XPATH, "//header//shared-button[contains(., 'Войти')]")


def test_login_and_logout(driver, wait, base_url):
    # --- Вход ---
    driver.get(f"{base_url}/login?lang=ru")
    wait.until(EC.title_contains("Torsyq.kz"))  # проверка заголовка страницы
    wait_until_app_ready(driver)

    # Простые локаторы: по id
    wait.until(EC.visibility_of_element_located((By.ID, "input-email"))).send_keys(EMAIL)
    driver.find_element(By.ID, "input-password").send_keys(PASSWORD)

    # CSS-селектор: кнопка отправки формы
    driver.find_element(By.CSS_SELECTOR, "form button[type='submit']").click()

    # Ждём, пока уйдём со страницы входа
    wait.until(lambda d: "/login" not in d.current_url)

    # Открываем главную: в шапке должна быть кнопка профиля, а не «Войти»
    driver.get(f"{base_url}/main?lang=ru")
    wait_until_app_ready(driver)
    profile_button = wait.until(
        EC.element_to_be_clickable(PROFILE_BUTTON)
    )
    assert not driver.find_elements(*LOGIN_BUTTON), "После входа кнопки «Войти» быть не должно"

    # --- Выход ---
    profile_button.click()
    logout = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//div[@id='header-user-menu']//button[contains(@class,'--danger')]")
        )
    )
    logout.click()

    # Проверяем выход: снова видна кнопка «Войти», кнопки профиля нет
    wait.until(EC.visibility_of_element_located(LOGIN_BUTTON))
    assert not driver.find_elements(*PROFILE_BUTTON)


def test_login_wrong_password(driver, wait, base_url):
    """Вводим неверный пароль. Вход не должен пройти: остаёмся на странице входа."""
    driver.get(f"{base_url}/login?lang=ru")
    wait_until_app_ready(driver)
    wait.until(EC.visibility_of_element_located((By.ID, "input-email"))).send_keys(EMAIL)
    driver.find_element(By.ID, "input-password").send_keys("wrong-password-123")
    driver.find_element(By.CSS_SELECTOR, "form button[type='submit']").click()

    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "form button[type='submit']")))
    assert "/login" in driver.current_url
    assert not driver.find_elements(*PROFILE_BUTTON)
