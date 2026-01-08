import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.core.os_manager import ChromeType

# BRAVE BROWSER
BRAVE_PATH = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
USER_PROFILE_DIR = os.path.join(os.environ['USERPROFILE'], 'AppData', 'Local', 'BraveSoftware', 'Brave-Browser', 'User Data')


def setup():
    # Close all brave tasks
    os.system("taskkill /f /im brave.exe 2>nul")
    
    options = Options()
    options.binary_location = BRAVE_PATH
    options.add_argument(f"user-data-dir={USER_PROFILE_DIR}")
    options.add_argument("profile-directory=Default")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_argument("--remote-debugging-port=9222")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    
    try:
        # Try webdriver for brave
        service = Service(ChromeDriverManager(chrome_type=ChromeType.BRAVE).install())
        driver = webdriver.Chrome(service=service, options=options)
        return driver
    except Exception as e:
        print(f"Trying with webdriver_manager: {str(e)}")
        print("Trying with ChromeDriver...")
        
        try:
            # Fallback: use ChromeDriver
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=options)
            return driver
        except Exception as e2:
            print(f"Error ChromeDriver!: {str(e2)}")
            return None


