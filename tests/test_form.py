import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_google_search(driver):
    driver.get("https://www.google.com")

    wait = WebDriverWait(driver, 15)

    # Try accepting cookies (Google varies this)
    try:
        accept = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Accept')]"))
        )
        accept.click()
    except:
        pass

    # Wait for search box
    search_box = wait.until(
        EC.presence_of_element_located((By.NAME, "q"))
    )

    search_box.clear()
    search_box.send_keys("Selenium Python")
    search_box.send_keys(Keys.RETURN)

    # Wait for results container (more stable than h3 alone)
    results = wait.until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.g"))
    )

    assert len(results) > 0