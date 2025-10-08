# Calculator CLI 🧮

A simple command-line calculator with both CLI and web interfaces.

## Features

✅ **Command Line Interface**
- Support for basic operations: add, sub, mul, div
- Symbol operations: +, -, *, /
- Error handling for division by zero and invalid inputs
- Comprehensive test suite

✅ **Web Interface** 
- Beautiful, responsive web UI
- Real-time calculations
- Visual operation buttons
- Error handling and validation
- RESTful API endpoint

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd calc_cli-
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Command Line Interface

```bash
# Basic operations
python3 -m calculator.cal_function add 10 5     # Output: 15
python3 -m calculator.cal_function sub 20 8     # Output: 12
python3 -m calculator.cal_function mul 7 6      # Output: 42
python3 -m calculator.cal_function div 100 4    # Output: 25

# Using symbols
python3 -m calculator.cal_function + 10 5      # Output: 15
python3 -m calculator.cal_function - 20 8      # Output: 12
python3 -m calculator.cal_function "*" 7 6     # Output: 42
python3 -m calculator.cal_function "/" 100 4   # Output: 25

# Get help
python3 -m calculator.cal_function --help
```

### Web Interface

#### Option 1: Quick Start
```bash
./start_web_calculator.sh
```

#### Option 2: Direct Python
```bash
python3 web_app.py
```

Then open your browser and go to: **http://localhost:5000**

### API Usage

You can also use the calculator programmatically via the REST API:

```bash
# Using curl
curl -X POST http://localhost:5000/api/calculate \
  -H "Content-Type: application/json" \
  -d '{"operation": "add", "num1": "10", "num2": "5"}'

# Response: {"result": 15, "operation": "add", "num1": "10", "num2": "5"}
```

## Testing

Run the test suite:
```bash
python3 -m pytest test/ -v
```

## Project Structure

```
calc_cli-/
├── calculator/              # Core calculator package
│   ├── __init__.py
│   ├── cal_function.py      # CLI interface
│   ├── operations.py        # Math operations
│   └── errors.py           # Custom exceptions
├── test/                   # Test files
│   └── test_cal.py
├── templates/              # Web UI templates
│   └── calculator.html
├── web_app.py             # Flask web application
├── start_web_calculator.sh # Web interface startup script
├── requirements.txt       # Dependencies
└── README.md             # This file
```

## Error Handling

The calculator handles various error scenarios:
- Division by zero
- Invalid operands (non-numeric inputs)
- Unknown operations
- Malformed API requests

## Contributing

Feel free to submit issues and pull requests!

## License

This project is open source and available under the MIT License.
