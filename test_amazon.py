import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

@pytest.fixture
def driver():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()

# Test 1: Verify Amazon homepage loads
def test_amazon_homepage(driver):
    driver.get("https://www.amazon.in")
    WebDriverWait(driver, 10).until(
        lambda d: "Amazon" in d.title
    )
    assert "Amazon" in driver.title
    print("Homepage loaded successfully")
# Test 2: Search for a product
def test_search_product(driver):
    driver.get("https://www.amazon.in")
    search_box = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "twotabsearchtextbox"))
    )
    search_box.click()
    search_box.send_keys("laptop")
    search_box.send_keys(Keys.RETURN)
    time.sleep(2)
    assert "laptop" in driver.title.lower()
    print("Search worked successfully")

# Test 3: Verify search results appear
def test_search_results_appear(driver):
    driver.get("https://www.amazon.in/s?k=laptop")
    results = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "[data-component-type='s-search-result']")
        )
    )
    assert len(results) > 0
    print(f"Found {len(results)} results")

# Test 4: Verify search bar is present on homepage
def test_search_bar_present(driver):
    driver.get("https://www.amazon.in")
    search_bar = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "twotabsearchtextbox"))
    )
    assert search_bar.is_displayed()
    print("Search bar is visible")

# Test 5: Verify Amazon logo is present
def test_amazon_logo_present(driver):
    driver.get("https://www.amazon.in")
    logo = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "nav-logo-sprites"))
    )
    assert logo.is_displayed()
    print("Amazon logo is visible")