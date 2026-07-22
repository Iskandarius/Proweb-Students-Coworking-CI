import pytest
from selenium import webdriver
om selenium.webdriver.chrome.options import Options
from selenium.webdriver.edge.options import Options as EdgeOptions

@pytest.fixture
def driver_chrome():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    # remove driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def driver_edge():
    options = EdgeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Edge(options=options)
    yield driver
    driver.quit()

@pytest.fixture
def driver_firefox():
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()
