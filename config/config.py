"""
Configuration Management
Handles all configuration settings for the test framework
"""

import os
from typing import Dict, Any


class Config:
    """Main configuration class"""
    
    # LambdaTest Configuration
    LT_USERNAME = os.getenv("LT_USERNAME", "")
    LT_ACCESS_KEY = os.getenv("LT_ACCESS_KEY", "")
    LT_GRID_URL = f"https://{LT_USERNAME}:{LT_ACCESS_KEY}@hub.lambdatest.com/wd/hub"
    
    # Test Configuration
    BASE_URL = "https://www.lambdatest.com/selenium-playground"
    BROWSER_TYPE = os.getenv("BROWSER_TYPE", "chrome")
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
    USE_LAMBDATEST = os.getenv("USE_LAMBDATEST", "false").lower() == "true"
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 15
    
    # Build Configuration
    BUILD_NAME = os.getenv("BUILD_NAME", "AutomationPOC_Framework")
    PROJECT_NAME = "LambdaTest Certifications"
    
    @classmethod
    def get_lambdatest_capabilities(cls, test_name: str) -> Dict[str, Any]:
        """
        Get LambdaTest capabilities based on browser type
        
        Args:
            test_name: Name of the test
            
        Returns:
            dict: LambdaTest capabilities
        """
        capabilities = {
            "browserName": cls.BROWSER_TYPE.capitalize() if cls.BROWSER_TYPE != "edge" else "MicrosoftEdge",
            "browserVersion": "latest",
            "platformName": "Windows 10",
            "project": cls.PROJECT_NAME,
            "build": cls.BUILD_NAME,
            "name": test_name,
            "selenium_version": "4.15.0",
            "w3c": True,
            "plugin": "python-python",
            # Enable network logs, video, screenshots, and console logs
            "network": True,
            "video": True,
            "visual": True,
            "console": True,
            "networkLogs": True,
            "seleniumLogs": True,
        }
        return capabilities
    
    @classmethod
    def validate_lambdatest_credentials(cls) -> bool:
        """
        Validate LambdaTest credentials are set
        
        Returns:
            bool: True if credentials are valid
            
        Raises:
            ValueError: If credentials are missing
        """
        if not cls.LT_USERNAME or not cls.LT_ACCESS_KEY:
            raise ValueError(
                "LambdaTest credentials not found. Please set LT_USERNAME and LT_ACCESS_KEY environment variables.\n"
                "Get your credentials from: https://automation.lambdatest.com/"
            )
        return True

