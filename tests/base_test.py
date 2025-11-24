"""
Base Test Class
Base class for all test cases
"""

import unittest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.browser_factory import BrowserFactory
from utils.webdriver_utils import WebDriverUtils
from config.config import Config


class BaseTest(unittest.TestCase):
    """Base test class with setup and teardown"""
    
    def setUp(self):
        """Set up test environment"""
        self.driver = BrowserFactory.create_browser(
            browser_type=Config.BROWSER_TYPE,
            use_lambdatest=Config.USE_LAMBDATEST,
            test_name=self._testMethodName
        )
        self.utils = WebDriverUtils(self.driver)
        self.session_id = getattr(self.driver, 'session_id', None)
        if self.session_id:
            print(f"Test Session ID: {self.session_id}")
    
    def tearDown(self):
        """Clean up after test"""
        if self.driver:
            try:
                # Update LambdaTest status
                if Config.USE_LAMBDATEST:
                    try:
                        if hasattr(self, '_outcome') and self._outcome.success:
                            self.driver.execute_script("lambda-status=passed")
                        else:
                            self.driver.execute_script("lambda-status=failed")
                    except:
                        pass
                self.utils.close()
            except Exception as e:
                print(f"Error in tearDown: {str(e)}")

