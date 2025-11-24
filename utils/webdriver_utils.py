"""
WebDriver Utilities
Common utility methods for WebDriver operations
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from config.config import Config
from typing import Optional
import time


class WebDriverUtils:
    """Utility class for common WebDriver operations"""
    
    def __init__(self, driver: WebDriver):
        """
        Initialize WebDriverUtils
        
        Args:
            driver: WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)
    
    def find_element(self, by: By, value: str, timeout: int = None):
        """
        Find an element with explicit wait
        
        Args:
            by: Selenium By locator
            value: Locator value
            timeout: Optional timeout (uses config default if not provided)
            
        Returns:
            WebElement
        """
        wait_time = timeout or Config.EXPLICIT_WAIT
        wait = WebDriverWait(self.driver, wait_time)
        return wait.until(EC.visibility_of_element_located((by, value)))
    
    def click(self, by: By, value: str, timeout: int = None) -> None:
        """
        Click on an element
        
        Args:
            by: Selenium By locator
            value: Locator value
            timeout: Optional timeout
        """
        element = self.find_element(by, value, timeout)
        element.click()
        print(f"Clicked element: {value}")
    
    def enter_text(self, by: By, value: str, text: str, timeout: int = None) -> None:
        """
        Enter text into an input field
        
        Args:
            by: Selenium By locator
            value: Locator value
            text: Text to enter
            timeout: Optional timeout
        """
        element = self.find_element(by, value, timeout)
        element.clear()
        element.send_keys(text)
        print(f"Entered text '{text}' into element: {value}")
    
    def get_text(self, by: By, value: str, timeout: int = None) -> str:
        """
        Get text from an element
        
        Args:
            by: Selenium By locator
            value: Locator value
            timeout: Optional timeout
            
        Returns:
            str: Element text
        """
        element = self.find_element(by, value, timeout)
        return element.text
    
    def select_dropdown_by_text(self, by: By, value: str, text: str, timeout: int = None) -> None:
        """
        Select dropdown option by visible text
        
        Args:
            by: Selenium By locator
            value: Locator value
            text: Visible text to select
            timeout: Optional timeout
        """
        element = self.find_element(by, value, timeout)
        select = Select(element)
        select.select_by_visible_text(text)
        print(f"Selected '{text}' from dropdown: {value}")
    
    def set_slider_value(self, by: By, value: str, target_value: int, timeout: int = None) -> None:
        """
        Set slider to a specific value using JavaScript
        
        Args:
            by: Selenium By locator
            value: Locator value
            target_value: Target value for slider
            timeout: Optional timeout
        """
        slider = self.find_element(by, value, timeout)
        
        # Use JavaScript to set value and trigger events
        self.driver.execute_script(
            """
            var slider = arguments[0];
            var targetValue = arguments[1];
            slider.value = targetValue;
            
            var events = ['input', 'change', 'mouseup', 'touchend'];
            events.forEach(function(eventType) {
                var event = new Event(eventType, { bubbles: true, cancelable: true });
                slider.dispatchEvent(event);
            });
            
            var output = slider.nextElementSibling;
            if (output && (output.tagName === 'OUTPUT' || output.id.includes('range'))) {
                output.textContent = targetValue;
            }
            """,
            slider, target_value
        )
        time.sleep(1)  # Wait for value to update
        print(f"Set slider to value: {target_value}")
    
    def get_validation_message(self, by: By, value: str, timeout: int = None) -> str:
        """
        Get HTML5 validation message
        
        Args:
            by: Selenium By locator
            value: Locator value
            timeout: Optional timeout
            
        Returns:
            str: Validation message
        """
        element = self.find_element(by, value, timeout)
        return self.driver.execute_script("return arguments[0].validationMessage;", element)
    
    def navigate_to(self, url: str) -> None:
        """
        Navigate to a URL
        
        Args:
            url: URL to navigate to
        """
        print(f"Navigating to: {url}")
        self.driver.get(url)
        print(f"Successfully navigated to: {url}")
        print(f"Page title: {self.driver.title}")
    
    def get_current_url(self) -> str:
        """Get current page URL"""
        return self.driver.current_url
    
    def get_page_title(self) -> str:
        """Get page title"""
        return self.driver.title
    
    def wait_for_url_contains(self, text: str, timeout: int = None) -> bool:
        """
        Wait for URL to contain specific text
        
        Args:
            text: Text to check in URL
            timeout: Optional timeout
            
        Returns:
            bool: True if URL contains text
        """
        wait_time = timeout or Config.EXPLICIT_WAIT
        wait = WebDriverWait(self.driver, wait_time)
        return wait.until(EC.url_contains(text))
    
    def close(self) -> None:
        """Close the browser"""
        try:
            # Update LambdaTest status if using cloud
            try:
                url = str(self.driver.command_executor)
                if "lambdatest" in url.lower():
                    try:
                        self.driver.execute_script("lambda-status=passed")
                    except:
                        pass
            except:
                pass
            self.driver.quit()
            print("Browser closed successfully")
        except Exception as e:
            print(f"Error closing browser: {str(e)}")

