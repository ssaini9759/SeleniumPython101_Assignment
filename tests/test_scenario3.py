"""
Test Scenario 3: Input Form Submit
"""

import unittest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tests.base_test import BaseTest
from pages.base_page import BasePage
from pages.input_form_page import InputFormPage
from selenium.webdriver.common.by import By


class TestScenario3(BaseTest):
    """Test Scenario 3: Input Form Submit"""
    
    def test_input_form_submit(self):
        """Test Input Form Submit functionality"""
        print("=" * 70)
        print("Test Scenario 3: LambdaTest Selenium Playground - Input Form Submit")
        print("=" * 70)
        
        test_data = {
            "name": "John Doe",
            "email": "john.doe@example.com",
            "password": "TestPassword123",
            "company": "Test Company",
            "website": "https://www.example.com",
            "country": "United States",
            "city": "New York",
            "address1": "123 Main Street",
            "address2": "Suite 100",
            "state": "New York",
            "zip": "10001"
        }
        
        try:
            # Step 1: Navigate to playground and click Input Form Submit
            print("\n[Step 1] Opening LambdaTest Selenium Playground...")
            base_page = BasePage(self.driver)
            base_page.navigate_to_playground()
            print("✓ Step 1a completed: Page opened successfully")
            
            print("\n[Step 1b] Clicking 'Input Form Submit' link...")
            self.utils.click(By.LINK_TEXT, "Input Form Submit")
            print("✓ Step 1b completed: Clicked 'Input Form Submit'")
            
            form_page = InputFormPage(self.driver)
            
            # Step 2: Click Submit without filling form
            print("\n[Step 2] Clicking 'Submit' button without filling form...")
            form_page.click_submit()
            print("✓ Step 2 completed: Submit button clicked")
            
            # Step 3: Validate error message
            print("\n[Step 3] Validating error message 'Please fill out this field.'...")
            validation_message = form_page.get_validation_message()
            self.assertTrue(validation_message and (
                "fill" in validation_message.lower() or 
                "required" in validation_message.lower() or
                "Please" in validation_message
            ), f"Expected validation message, but got: '{validation_message}'")
            print(f"✓ Step 3 completed: Validation message found - '{validation_message}'")
            
            # Step 4: Fill form fields
            print("\n[Step 4] Filling in form fields...")
            form_page.fill_name(test_data["name"])
            form_page.fill_email(test_data["email"])
            form_page.fill_password(test_data["password"])
            form_page.fill_company(test_data["company"])
            form_page.fill_website(test_data["website"])
            form_page.fill_city(test_data["city"])
            form_page.fill_address1(test_data["address1"])
            form_page.fill_address2(test_data["address2"])
            form_page.fill_state(test_data["state"])
            form_page.fill_zip(test_data["zip"])
            print("✓ Step 4 completed: Form fields filled")
            
            # Step 5: Select country
            print(f"\n[Step 5] Selecting '{test_data['country']}' from Country dropdown...")
            form_page.select_country(test_data["country"])
            print("✓ Step 5 completed: Country selected")
            
            # Step 6: Click Submit
            print("\n[Step 6] Clicking 'Submit' button...")
            form_page.click_submit()
            print("✓ Step 6 completed: Submit button clicked")
            
            # Step 7: Validate success message
            print("\n[Step 7] Validating success message...")
            expected_message = "Thanks for contacting us, we will get back to you shortly."
            success_message = form_page.get_success_message()
            self.assertIn(expected_message.lower(), success_message.lower(),
                         f"Success message validation failed. Expected '{expected_message}', but got '{success_message}'")
            print(f"✓ Step 7 completed: Success message validated")
            print(f"  Expected: '{expected_message}'")
            print(f"  Found: '{success_message}'")
            
            print("\n" + "=" * 70)
            print("✓ All test steps completed successfully!")
            print("=" * 70)
            
        except AssertionError as e:
            print(f"\n✗ Assertion Error: {str(e)}")
            raise
        except Exception as e:
            print(f"\n✗ Error occurred: {str(e)}")
            raise


if __name__ == "__main__":
    unittest.main()

