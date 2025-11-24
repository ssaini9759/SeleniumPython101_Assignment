"""
Test Scenario 2: Drag & Drop Sliders
"""

import unittest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tests.base_test import BaseTest
from pages.base_page import BasePage
from pages.slider_page import SliderPage
from selenium.webdriver.common.by import By


class TestScenario2(BaseTest):
    """Test Scenario 2: Drag & Drop Sliders"""
    
    def test_drag_drop_sliders(self):
        """Test Drag & Drop Sliders functionality"""
        print("=" * 70)
        print("Test Scenario 2: LambdaTest Selenium Playground - Drag & Drop Sliders")
        print("=" * 70)
        
        target_value = 95
        
        try:
            # Step 1: Navigate to playground and click Drag & Drop Sliders
            print("\n[Step 1] Opening LambdaTest Selenium Playground...")
            base_page = BasePage(self.driver)
            base_page.navigate_to_playground()
            print("✓ Step 1a completed: Page opened successfully")
            
            print("\n[Step 1b] Clicking 'Drag & Drop Sliders' link...")
            self.utils.click(By.LINK_TEXT, "Drag & Drop Sliders")
            print("✓ Step 1b completed: Clicked 'Drag & Drop Sliders'")
            
            # Step 2: Find slider with default value 15
            print("\n[Step 2] Finding slider with default value 15...")
            slider_page = SliderPage(self.driver)
            slider, output = slider_page.find_slider_by_value("15")
            print("✓ Found slider with default value 15")
            if output:
                print(f"✓ Found output element: {output.text}")
            
            # Step 3: Set slider to 95
            print(f"\n[Step 2b] Setting slider to value {target_value}...")
            slider_page.set_slider_value(slider, target_value)
            
            # Step 4: Validate value
            print(f"\n[Step 2c] Validating slider value is {target_value}...")
            new_value = slider_page.get_slider_value(slider)
            print(f"Slider value attribute: {new_value}")
            
            if output:
                output_value = slider_page.get_output_value(output)
                print(f"Output element text: '{output_value}'")
                self.assertEqual(output_value, target_value,
                               f"Slider output validation failed. Expected {target_value}, but output shows {output_value}")
                print(f"✓ Output value validated: {output_value}")
            
            self.assertEqual(new_value, target_value,
                           f"Slider value validation failed. Expected {target_value}, but got {new_value}")
            print(f"✓ Step 2 completed: Slider value validated - {new_value}")
            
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

