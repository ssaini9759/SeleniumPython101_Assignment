"""
Drag & Drop Sliders Page
Page Object for Drag & Drop Sliders page
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.base_page import BasePage
from selenium.webdriver.common.by import By
import time


class SliderPage(BasePage):
    """Page Object for Drag & Drop Sliders"""
    
    def find_slider_by_value(self, value: str):
        """
        Find slider with specific default value
        
        Args:
            value: Default value to search for
            
        Returns:
            tuple: (slider_element, output_element)
        """
        # Find all sliders
        sliders = self.driver.find_elements(By.XPATH, "//input[@type='range']")
        
        for slider in sliders:
            if slider.get_attribute("value") == value:
                # Find associated output element
                try:
                    parent = slider.find_element(By.XPATH, "./..")
                    output = parent.find_element(By.XPATH, ".//output | .//span[contains(@id, 'range')]")
                    return slider, output
                except:
                    # Try finding by following sibling
                    try:
                        output = self.driver.find_element(
                            By.XPATH,
                            f"//input[@type='range' and @value='{value}']/following-sibling::output | "
                            f"//input[@type='range' and @value='{value}']/../output"
                        )
                        return slider, output
                    except:
                        return slider, None
        
        raise Exception(f"Could not find slider with default value: {value}")
    
    def set_slider_value(self, slider, target_value: int) -> None:
        """
        Set slider to target value
        
        Args:
            slider: Slider element
            target_value: Target value
        """
        # Use JavaScript directly on the slider element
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
        time.sleep(1)
        print(f"Set slider to value: {target_value}")
    
    def get_slider_value(self, slider) -> int:
        """
        Get current slider value
        
        Args:
            slider: Slider element
            
        Returns:
            int: Current slider value
        """
        return int(slider.get_attribute("value") or "0")
    
    def get_output_value(self, output_element) -> int:
        """
        Get output element value
        
        Args:
            output_element: Output element
            
        Returns:
            int: Output value
        """
        if output_element:
            text = output_element.text.strip()
            try:
                return int(text)
            except:
                import re
                numbers = re.findall(r'\d+', text)
                return int(numbers[0]) if numbers else 0
        return 0

