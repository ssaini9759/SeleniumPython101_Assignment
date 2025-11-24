"""
Input Form Submit Page
Page Object for Input Form Submit page
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.base_page import BasePage
from selenium.webdriver.common.by import By
import time


class InputFormPage(BasePage):
    """Page Object for Input Form Submit"""
    
    # Locators
    NAME_FIELD = (By.NAME, "name")
    EMAIL_FIELD = (By.NAME, "email")
    PASSWORD_FIELD = (By.NAME, "password")
    COMPANY_FIELD = (By.NAME, "company")
    WEBSITE_FIELD = (By.NAME, "website")
    COUNTRY_DROPDOWN = (By.NAME, "country")
    CITY_FIELD = (By.NAME, "city")
    ADDRESS1_FIELD = (By.NAME, "address_line1")
    ADDRESS2_FIELD = (By.NAME, "address_line2")
    STATE_FIELD = (By.NAME, "state")
    ZIP_FIELD = (By.NAME, "zip")
    SUBMIT_BUTTON = (By.XPATH, "//button[contains(text(), 'Submit')] | //button[@type='submit']")
    SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'success')] | //div[contains(@class, 'alert-success')] | //p[contains(text(), 'Thanks for contacting')]")
    
    def fill_field(self, locator: tuple, value: str, required: bool = False) -> bool:
        """
        Fill a form field with multiple locator strategies
        
        Args:
            locator: Tuple of (By, value)
            value: Value to enter
            required: Whether field is required
            
        Returns:
            bool: True if field was filled
        """
        by, locator_value = locator
        
        # Try multiple strategies
        strategies = [
            (by, locator_value),
            (By.ID, locator_value),
            (By.XPATH, f"//input[@name='{locator_value}' or @id='{locator_value}']"),
            (By.XPATH, f"//input[contains(@placeholder, '{locator_value}')]"),
        ]
        
        for strategy_by, strategy_value in strategies:
            try:
                self.utils.enter_text(strategy_by, strategy_value, value, timeout=3)
                time.sleep(0.3)
                return True
            except:
                continue
        
        if required:
            raise Exception(f"Could not find required field: {locator_value}")
        return False
    
    def fill_name(self, name: str) -> None:
        """Fill name field"""
        self.fill_field(self.NAME_FIELD, name, required=True)
    
    def fill_email(self, email: str) -> None:
        """Fill email field"""
        # Try different email field locators
        try:
            self.utils.enter_text(By.NAME, "email", email, timeout=5)
        except:
            try:
                self.utils.enter_text(By.ID, "email", email, timeout=5)
            except:
                try:
                    self.utils.enter_text(By.XPATH, "//input[@type='email']", email, timeout=5)
                except:
                    raise Exception("Could not find email field")
    
    def fill_password(self, password: str) -> None:
        """Fill password field"""
        self.fill_field(self.PASSWORD_FIELD, password, required=False)
    
    def fill_company(self, company: str) -> None:
        """Fill company field"""
        self.fill_field(self.COMPANY_FIELD, company, required=False)
    
    def fill_website(self, website: str) -> None:
        """Fill website field"""
        self.fill_field(self.WEBSITE_FIELD, website, required=False)
    
    def fill_city(self, city: str) -> None:
        """Fill city field"""
        self.fill_field(self.CITY_FIELD, city, required=False)
    
    def fill_address1(self, address: str) -> None:
        """Fill address1 field"""
        self.fill_field(self.ADDRESS1_FIELD, address, required=False)
    
    def fill_address2(self, address: str) -> None:
        """Fill address2 field"""
        self.fill_field(self.ADDRESS2_FIELD, address, required=False)
    
    def fill_state(self, state: str) -> None:
        """Fill state field"""
        self.fill_field(self.STATE_FIELD, state, required=False)
    
    def fill_zip(self, zip_code: str) -> None:
        """Fill zip field"""
        self.fill_field(self.ZIP_FIELD, zip_code, required=False)
    
    def select_country(self, country: str) -> None:
        """
        Select country from dropdown
        
        Args:
            country: Country name to select
        """
        try:
            self.utils.select_dropdown_by_text(*self.COUNTRY_DROPDOWN, country)
        except:
            # Try alternative locators
            try:
                self.utils.select_dropdown_by_text(By.ID, "country", country)
            except:
                self.utils.select_dropdown_by_text(By.XPATH, "//select[@name='country' or @id='country']", country)
    
    def click_submit(self) -> None:
        """Click submit button"""
        try:
            self.utils.click(*self.SUBMIT_BUTTON)
        except:
            # Try alternative locators
            try:
                self.utils.click(By.XPATH, "//button[@type='submit']", timeout=5)
            except:
                self.utils.click(By.XPATH, "//button[contains(text(), 'Submit')]", timeout=5)
        time.sleep(1)
    
    def get_validation_message(self) -> str:
        """Get validation message from name field"""
        try:
            return self.utils.get_validation_message(*self.NAME_FIELD)
        except:
            return ""
    
    def get_success_message(self) -> str:
        """
        Get success message after submission
        
        Returns:
            str: Success message text
        """
        try:
            message = self.utils.get_text(*self.SUCCESS_MESSAGE, timeout=10)
            return " ".join(message.split())  # Clean whitespace
        except:
            # Try alternative locators
            try:
                message = self.utils.get_text(By.CLASS_NAME, "success-message", timeout=5)
                return " ".join(message.split())
            except:
                # Check page source
                page_source = self.driver.page_source
                if "Thanks for contacting us" in page_source:
                    return "Thanks for contacting us, we will get back to you shortly."
                return ""

