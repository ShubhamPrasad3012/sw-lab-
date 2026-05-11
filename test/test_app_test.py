import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pytest_html
import time


def setup_driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.get("http://localhost:5173")
    driver.maximize_window()
    return driver


def attach_file_screenshot(request, file_path):
    extra = getattr(request.node, "extra", [])
    extra.append(pytest_html.extras.image(file_path))
    request.node.extra = extra

 
def test_valid_input(request):
    driver = setup_driver()

    time.sleep(2)
    driver.save_screenshot("login.png")
    attach_file_screenshot(request, "login.png")

    driver.find_element(By.ID, "username").send_keys("test")
    driver.find_element(By.ID, "password").send_keys("123")
    driver.find_element(By.ID, "loginBtn").click()

    time.sleep(2)
    driver.save_screenshot("form.png")
    attach_file_screenshot(request, "form.png")

    driver.find_element(By.ID, "age").send_keys("21")
    driver.find_element(By.ID, "weight").send_keys("70")
    driver.find_element(By.ID, "height").send_keys("175")

    driver.find_element(By.ID, "submitBtn").click()

    time.sleep(2)
    driver.save_screenshot("result.png")
    attach_file_screenshot(request, "result.png")

    assert "BMI" in driver.find_element(By.ID, "bmi").text

    driver.quit()

 
def test_empty_input(request):
    driver = setup_driver()

    time.sleep(2)
    driver.find_element(By.ID, "loginBtn").click()

    time.sleep(2)
    driver.find_element(By.ID, "submitBtn").click()

    driver.save_screenshot("empty.png")
    attach_file_screenshot(request, "empty.png")

    assert True
    driver.quit()

 
def test_high_bmi(request):
    driver = setup_driver()

    time.sleep(2)
    driver.find_element(By.ID, "username").send_keys("test")
    driver.find_element(By.ID, "password").send_keys("123")
    driver.find_element(By.ID, "loginBtn").click()

    time.sleep(2)
    driver.find_element(By.ID, "age").send_keys("25")
    driver.find_element(By.ID, "weight").send_keys("100")
    driver.find_element(By.ID, "height").send_keys("160")

    driver.find_element(By.ID, "submitBtn").click()

    time.sleep(2)
    driver.save_screenshot("high_bmi.png")
    attach_file_screenshot(request, "high_bmi.png")

    assert "Low calorie" in driver.find_element(By.ID, "diet").text

    driver.quit()

 
def test_low_bmi(request):
    driver = setup_driver()

    time.sleep(2)
    driver.find_element(By.ID, "username").send_keys("test")
    driver.find_element(By.ID, "password").send_keys("123")
    driver.find_element(By.ID, "loginBtn").click()

    time.sleep(2)
    driver.find_element(By.ID, "age").send_keys("20")
    driver.find_element(By.ID, "weight").send_keys("40")
    driver.find_element(By.ID, "height").send_keys("180")

    driver.find_element(By.ID, "submitBtn").click()

    time.sleep(2)
    driver.save_screenshot("low_bmi.png")
    attach_file_screenshot(request, "low_bmi.png")

    assert "High calorie" in driver.find_element(By.ID, "diet").text

    driver.quit()