# Test Automation Framework Structure

## Directory Structure

```
AutomationPOC/
├── config/                  # Configuration Management
│   ├── __init__.py
│   └── config.py           # Configuration settings (LambdaTest, browser, etc.)
│
├── utils/                   # Utility Classes
│   ├── __init__.py
│   ├── browser_factory.py  # Browser creation factory (local/LambdaTest)
│   └── webdriver_utils.py  # WebDriver utility methods
│
├── pages/                   # Page Object Model
│   ├── __init__.py
│   ├── base_page.py        # Base page class
│   ├── simple_form_page.py # Simple Form Demo page object
│   ├── slider_page.py      # Drag & Drop Sliders page object
│   └── input_form_page.py  # Input Form Submit page object
│
├── tests/                   # Test Cases
│   ├── __init__.py
│   ├── base_test.py        # Base test class with setup/teardown
│   ├── test_scenario1.py   # Test Scenario 1: Simple Form Demo
│   ├── test_scenario2.py   # Test Scenario 2: Drag & Drop Sliders
│   └── test_scenario3.py   # Test Scenario 3: Input Form Submit
│
├── reports/                 # Test Reports (generated)
│
├── run_tests.py            # Test runner script
├── run_all_tests.sh        # Shell script to run all tests
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
└── .gitpod.yml             # Gitpod configuration
```

## Framework Components

### 1. Configuration (`config/`)
- **config.py**: Centralized configuration management
  - LambdaTest credentials
  - Browser settings
  - Test environment settings
  - Build configuration

### 2. Utilities (`utils/`)
- **browser_factory.py**: Creates browser instances
  - Local browser creation
  - LambdaTest Cloud Grid integration
  - Browser type selection (Chrome, Firefox, Edge)
  
- **webdriver_utils.py**: Common WebDriver operations
  - Element finding and interaction
  - Text input, clicking, dropdown selection
  - Slider manipulation
  - Validation message handling
  - Navigation utilities

### 3. Page Objects (`pages/`)
- **base_page.py**: Base class for all page objects
- **simple_form_page.py**: Simple Form Demo page
- **slider_page.py**: Drag & Drop Sliders page
- **input_form_page.py**: Input Form Submit page

### 4. Test Cases (`tests/`)
- **base_test.py**: Base test class
  - setUp/tearDown methods
  - Browser initialization
  - LambdaTest session management
  
- **test_scenario*.py**: Individual test scenarios
  - Test Scenario 1: Simple Form Demo
  - Test Scenario 2: Drag & Drop Sliders
  - Test Scenario 3: Input Form Submit

## Running Tests

### Run Individual Test
```bash
python3 tests/test_scenario1.py
python3 tests/test_scenario2.py
python3 tests/test_scenario3.py
```

### Run All Tests
```bash
python3 run_tests.py
# or
./run_all_tests.sh
```

### Run with LambdaTest Cloud Grid
```bash
export LT_USERNAME=your_username
export LT_ACCESS_KEY=your_access_key
export USE_LAMBDATEST=true
python3 run_tests.py
```

## Import Structure

All imports use relative paths from the root directory:
- `from config.config import Config`
- `from utils.browser_factory import BrowserFactory`
- `from utils.webdriver_utils import WebDriverUtils`
- `from pages.base_page import BasePage`
- `from tests.base_test import BaseTest`

## Framework Features

✅ **Page Object Model (POM)**: Separates page logic from test logic
✅ **Configuration Management**: Centralized settings
✅ **Browser Factory**: Flexible browser creation
✅ **LambdaTest Integration**: Cloud grid support
✅ **Unittest Framework**: Standard Python testing
✅ **Modular Design**: Easy to extend and maintain

