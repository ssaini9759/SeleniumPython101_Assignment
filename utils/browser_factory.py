"""
Browser Factory
Creates and manages browser instances
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from config.config import Config
from typing import Optional


class BrowserFactory:
    """Factory class for creating browser instances"""
    
    @staticmethod
    def create_browser(browser_type: str = None, use_lambdatest: bool = None, 
                      test_name: str = "Test") -> webdriver.Remote:
        """
        Create a browser instance
        
        Args:
            browser_type: Type of browser (chrome, firefox, edge)
            use_lambdatest: Whether to use LambdaTest Cloud Grid
            test_name: Name of the test for LambdaTest
            
        Returns:
            WebDriver instance
        """
        browser_type = browser_type or Config.BROWSER_TYPE
        use_lambdatest = use_lambdatest if use_lambdatest is not None else Config.USE_LAMBDATEST
        
        if use_lambdatest:
            return BrowserFactory._create_lambdatest_browser(browser_type, test_name)
        else:
            return BrowserFactory._create_local_browser(browser_type)
    
    @staticmethod
    def _create_lambdatest_browser(browser_type: str, test_name: str) -> webdriver.Remote:
        """Create browser on LambdaTest Cloud Grid"""
        Config.validate_lambdatest_credentials()
        
        capabilities = Config.get_lambdatest_capabilities(test_name)
        
        driver = webdriver.Remote(
            command_executor=Config.LT_GRID_URL,
            desired_capabilities=capabilities
        )
        
        session_id = driver.session_id
        print(f"Browser ({browser_type}) opened on LambdaTest Cloud Grid")
        print(f"Test Session ID: {session_id}")
        print(f"View test at: https://automation.lambdatest.com/logs/?testID={session_id}")
        
        return driver
    
    @staticmethod
    def _create_local_browser(browser_type: str) -> webdriver.Remote:
        """Create local browser instance"""
        headless = Config.HEADLESS
        
        if browser_type.lower() == "chrome":
            options = ChromeOptions()
            if headless:
                options.add_argument("--headless")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            driver = webdriver.Chrome(options=options)
            
        elif browser_type.lower() == "firefox":
            options = FirefoxOptions()
            if headless:
                options.add_argument("--headless")
            driver = webdriver.Firefox(options=options)
            
        elif browser_type.lower() == "edge":
            options = EdgeOptions()
            if headless:
                options.add_argument("--headless")
            driver = webdriver.Edge(options=options)
            
        else:
            raise ValueError(f"Unsupported browser type: {browser_type}")
        
        driver.implicitly_wait(Config.IMPLICIT_WAIT)
        print(f"Browser ({browser_type}) opened successfully")
        
        return driver

