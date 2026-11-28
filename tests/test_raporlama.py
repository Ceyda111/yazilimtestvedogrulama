import pytest
from selenium.webdriver.common.by import By


def test_cross_browser_sayfa_dogrulama(driver):
    driver.get("https://www.saucedemo.com")
    assert "Swag Labs" in driver.title

    login_btn = driver.find_element(By.ID, "login-button")
    assert login_btn.is_displayed()


def test_hata_aninda_ekran_goruntusu(driver):
    driver.get("https://the-internet.herokuapp.com/login")
    driver.find_element(By.ID, "username").send_keys("hatali_kullanici")
    driver.find_element(By.ID, "password").send_keys("yanlis_sifre")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    assert "Basarili Giris" in driver.title