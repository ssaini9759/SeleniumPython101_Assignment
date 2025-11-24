"""
Simple Form Demo Page
Page Object for Simple Form Demo page
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.base_page import BasePage
from selenium.webdriver.common.by import By
import time


class SimpleFormPage(BasePage):
    """Page Object for Simple Form Demo"""
    
    # Locators
    MESSAGE_INPUT = (By.ID, "user-message")
    GET_VALUE_BUTTON = (By.ID, "showInput")
    MESSAGE_DISPLAY = (By.XPATH, "//div[@id='message'] | //p[@id='message']")
    
    def enter_message(self, message: str) -> None:
        """
        Enter message in the input field
        
        Args:
            message: Message to enter
        """
        self.utils.enter_text(*self.MESSAGE_INPUT, message)
        time.sleep(0.5)
    
    def click_get_value(self) -> None:
        """Click the 'Get Checked Value' button"""
        self.utils.click(*self.GET_VALUE_BUTTON)
        time.sleep(1)
    
    def get_displayed_message(self) -> str:
        """
        Get the displayed message
        
        Returns:
            str: Displayed message text
        """
        try:
            message = self.utils.get_text(*self.MESSAGE_DISPLAY)
            # Clean up the message
            message = message.replace("Your Message:", "").strip()
            return message
        except:
            # Try alternative locators
            try:
                message = self.utils.get_text(By.XPATH, "//*[contains(text(), 'Your Message:')]/following-sibling::*[1]")
                return message.replace("Your Message:", "").strip()
            except:
                return ""

