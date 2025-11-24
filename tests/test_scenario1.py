"""
Test Scenario 1: Simple Form Demo
"""

import unittest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tests.base_test import BaseTest
from pages.base_page import BasePage
from pages.simple_form_page import SimpleFormPage
from selenium.webdriver.common.by import By


class TestScenario1(BaseTest):
    """Test Scenario 1: Simple Form Demo"""
    
    def test_simple_form_demo(self):
        """Test Simple Form Demo functionality"""
        print("=" * 70)
        print("Test Scenario 1: LambdaTest Selenium Playground - Simple Form Demo")
        print("=" * 70)
        
        test_message = "Welcome to LambdaTest"
        
        try:
            # Step 1: Navigate to playground
            print("\n[Step 1] Opening LambdaTest Selenium Playground...")
            base_page = BasePage(self.driver)
            base_page.navigate_to_playground()
            print("✓ Step 1 completed: Page opened successfully")
            
            # Step 2: Click Simple Form Demo
            print("\n[Step 2] Clicking 'Simple Form Demo' link...")
            self.utils.click(By.LINK_TEXT, "Simple Form Demo")
            print("✓ Step 2 completed: Clicked 'Simple Form Demo'")
            
            # Step 3: Validate URL
            print("\n[Step 3] Validating URL contains 'simple-form-demo'...")
            self.utils.wait_for_url_contains("simple-form-demo")
            current_url = self.utils.get_current_url()
            self.assertIn("simple-form-demo", current_url.lower(), 
                         f"URL validation failed. Expected 'simple-form-demo' in URL, but got: {current_url}")
            print(f"✓ Step 3 completed: URL validation passed - {current_url}")
            
            # Step 4: Create test variable
            print(f"\n[Step 4] Test message variable created: '{test_message}'")
            print("✓ Step 4 completed: Variable created")
            
            # Step 5: Enter message
            print(f"\n[Step 5] Entering text '{test_message}' in 'Enter Message' text box...")
            form_page = SimpleFormPage(self.driver)
            form_page.enter_message(test_message)
            print("✓ Step 5 completed: Text entered successfully")
            
            # Step 6: Click Get Checked Value
            print("\n[Step 6] Clicking 'Get Checked Value' button...")
            form_page.click_get_value()
            print("✓ Step 6 completed: Button clicked successfully")
            
            # Step 7: Validate displayed message
            print("\n[Step 7] Validating displayed message...")
            displayed_message = form_page.get_displayed_message()
            self.assertIn(test_message, displayed_message or displayed_message == test_message,
                         f"Message validation failed. Expected '{test_message}', but got '{displayed_message}'")
            print(f"✓ Step 7 completed: Message validation passed")
            print(f"  Expected: '{test_message}'")
            print(f"  Displayed: '{displayed_message}'")
            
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

