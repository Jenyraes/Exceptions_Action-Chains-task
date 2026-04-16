import driver
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://jqueryui.com/droppable/")
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

def test_excepact_positive(setup):
        driver=setup
        try:
            # Wait for page to load
            time.sleep(3)
            # Switch to iframe
            iframe=driver.find_element(By.TAG_NAME,"iframe")
            driver.switch_to.frame(iframe)
            # Locate elements
            draggable=driver.find_element(By.XPATH,"//p[contains(text(),'Drag me to my target')]")
            droppable=driver.find_element(By.XPATH,"//p[contains(text(),'Drop here')]")

            # Perform drag and drop
            actions=ActionChains(driver)
            actions.drag_and_drop(droppable, draggable).perform()
            #fallback
            actions.click_and_hold(draggable).move_to_element(droppable).release().perform()

            # Wait to observe result
            time.sleep(3)
            #Assertion
            result_text = droppable.text
            assert "Dropped!" in result_text
            time.sleep(5)
            print("Drag and drop completed successfully!")
        finally:
             driver.switch_to.default_content()
             print("Switched back to main page")


def test_excepact_negative(setup):
    driver = setup
    try:
        # Wait for page to load
        time.sleep(3)
        # Switch to iframe
        iframe = driver.find_element(By.TAG_NAME, "iframe")
        driver.switch_to.frame(iframe)
        # Locate elements
        draggable = driver.find_element(By.XPATH, "//p[contains(text(),'Drag me to my target')]")
        droppable = driver.find_element(By.XPATH, "//p[contains(text(),'Drop here')]")
        # Skip drag and drop for negative testcase
        time.sleep(3)
        # Assertion
        result_text = droppable.text
        assert "Dropped!" not in result_text
        time.sleep(5)
        print("Drag and drop not completed successfully!")
    finally:
        driver.switch_to.default_content()
        print("Switched back to main page")






