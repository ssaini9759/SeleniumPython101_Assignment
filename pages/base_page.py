"""
Base Page Class
Base class for all page objects
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.webdriver_utils import WebDriverUtils
from selenium.webdriver.remote.webdriver import WebDriver


class BasePage:
    """Base page class for Page Object Model"""
    
    def __init__(self, driver: WebDriver):
        """
        Initialize base page
        
        Args:
            driver: WebDriver instance
        """
        self.driver = driver
        self.utils = WebDriverUtils(driver)
    
    def navigate_to_playground(self):
        """Navigate to LambdaTest Selenium Playground"""
        from config.config import Config
        self.utils.navigate_to(Config.BASE_URL)

