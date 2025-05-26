# sidebar_test.py

from selenium.webdriver.common.by import By
import time
import logging

def test_sidebar(driver, test_case_id, take_screenshot):
    """Open and close each sidebar menu item one by one."""
    try:
        logging.info(f"{test_case_id}: Navigating sidebar menus...")
        time.sleep(2)  # Wait for the sidebar to load

        menu_links = driver.find_elements(By.CSS_SELECTOR, '#side-menu > li > a[href="#"]')
        
        if not menu_links:
            logging.warning(f"{test_case_id}: No sidebar menus found.")
            return

        for i, menu in enumerate(menu_links, 1):
            try:
                driver.execute_script("arguments[0].scrollIntoView();", menu)
                time.sleep(0.5)
                menu.click()
                take_screenshot(driver, f"{test_case_id}_menu_open_{i}")
                time.sleep(1)
                menu.click()
                take_screenshot(driver, f"{test_case_id}_menu_close_{i}")
                time.sleep(1)
            except Exception as single_menu_error:
                logging.error(f"{test_case_id}: Error handling menu {i} - {single_menu_error}")
    except Exception as menu_err:
        logging.error(f"{test_case_id}: Sidebar test failed - {menu_err}")
