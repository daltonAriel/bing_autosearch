import time
import random
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import driver_setup
from search_terms import SEARCH_TERMS

def perform_searches(driver):
    if driver is None:
        print("Cannot perform searches: driver is None")
        return
        

    counter = 0;
    for term in SEARCH_TERMS:
        counter = counter + 1
        print(f"-----{counter}/{len(SEARCH_TERMS)}-----")
        try:
            driver.get("https://www.bing.com")
            time.sleep(random.uniform(2, 5))
            
            search_box = driver.find_element(By.NAME, "q")
            search_box.clear()
            
            for char in term:
                search_box.send_keys(char)
                time.sleep(random.uniform(0.1, 0.3))
                if random.random() < 0.1:
                    search_box.send_keys(Keys.BACKSPACE)
                    time.sleep(0.2)
                    search_box.send_keys(char)
            
            search_box.send_keys(Keys.RETURN)
            time.sleep(random.uniform(3, 8))
            
            driver.execute_script(f"window.scrollBy(0, {random.randint(200, 500)})")
                    
        except Exception as e:
            print(f"Error '{term}': {str(e)}")
            continue

def main():
    driver = None
    try:
        driver = driver_setup.setup()
        if driver:
            print("Driver successfully initialized.")
            perform_searches(driver)
        else:
            print("Cannot initialize driver.")
            print("Troubleshooting steps:")
            print("1. Check if Brave is installed in the path: " + driver_setup.BRAVE_PATH)
            print("2. Run 'pip install --upgrade webdriver-manager'")
            print("3. Make sure you have the latest version of Brave")
    except Exception as e:
        print(f"Error: {str(e)}")
    finally:
        if driver:
            driver.quit()

if __name__ == "__main__":
    main()

    