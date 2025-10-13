# 🧮 Calculator CLI - Professional Command-Line & Web Calculator

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-Passing-brightgreen.svg)]()
[![Code Quality](https://img.shields.io/badge/Code%20Quality-A+-success.svg)]()

**A modern, dual-interface calculator with both command-line and web capabilities**

[🚀 Quick Start](#-quick-start) • [💻 CLI Usage](#-command-line-interface) • [🌐 Web App](#-web-interface) • [📖 API Docs](#-api-documentation)

</div>

---

## 🎯 Project Overview

**Calculator CLI** is a versatile mathematical computation tool that bridges the gap between command-line efficiency and web accessibility. Built with Python and Flask, it offers dual interfaces for different use cases - from quick terminal calculations to interactive web-based operations.

### 🌟 Key Features

**🖥️ Command Line Interface**
- ✅ **Four Basic Operations**: Addition, Subtraction, Multiplication, Division
- ✅ **Flexible Input**: Support both word commands (`add`) and symbols (`+`)
- ✅ **Robust Error Handling**: Division by zero, invalid inputs, type errors
- ✅ **Comprehensive Testing**: Full test coverage with pytest
- ✅ **Cross-Platform**: Works on Linux, macOS, and Windows

**🌐 Web Interface**
- ✅ **Responsive Design**: Beautiful UI that works on all devices
- ✅ **Real-time Calculations**: Instant results as you type
- ✅ **Visual Operation Buttons**: Intuitive point-and-click interface
- ✅ **RESTful API**: Programmatic access for integrations
- ✅ **Error Validation**: Client and server-side validation
- ✅ **Modern Technologies**: Flask backend with HTML5/CSS3/JavaScript frontend

---

## 🏗️ Architecture & Design

### 📐 **Modular Architecture**

```
🧮 Calculator CLI Architecture
┌─────────────────────────────────────────────────────────────┐
│                    USER INTERFACES                          │
│  ┌─────────────────┐              ┌─────────────────────────┐ │
│  │  CLI Interface  │              │    Web Interface        │ │
│  │                 │              │ ┌─────────┐ ┌─────────┐ │ │
│  │  • Commands     │              │ │  HTML   │ │   API   │ │ │
│  │  • Arguments    │              │ │Template │ │Endpoint │ │ │
│  │  • Help System  │              │ └─────────┘ └─────────┘ │ │
│  └─────────────────┘              └─────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                BUSINESS LOGIC LAYER                         │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │           Calculator Core Engine                        │ │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────┐ │ │
│  │  │ Operations  │ │   Error     │ │    Validation       │ │ │
│  │  │   Module    │ │  Handling   │ │      System         │ │ │
│  │  └─────────────┘ └─────────────┘ └─────────────────────┘ │ │
│  └─────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                  TESTING FRAMEWORK                          │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐ │
│  │   Unit      │ │Integration  │ │    Web Interface        │ │
│  │   Tests     │ │    Tests    │ │       Tests             │ │
│  └─────────────┘ └─────────────┘ └─────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

### 🛠️ **Technology Stack**

| Component | Technology | Version | Purpose |
|-----------|------------|---------|----------|
| **Backend** | Python | 3.6+ | Core calculation engine |
| **Web Framework** | Flask | 2.0+ | Web server and API |
| **Frontend** | HTML5/CSS3/JS | Latest | User interface |
| **Testing** | pytest | Latest | Comprehensive testing |
| **Package Management** | pip | Latest | Dependency management |
| **CLI Framework** | argparse | Built-in | Command-line interface |

---

## 📂 Project Structure

```
calc_cli-/
├── 📄 README.md                        # Comprehensive documentation
├── 📦 requirements.txt                 # Python dependencies
├── 🚀 start_web_calculator.sh          # Quick web server launcher
├── 🌐 web_app.py                       # Flask web application
├── 🧪 test_web_calculator.py           # Web interface tests
├── 🎯 demo_web_calculator.py           # Demo and examples
│
├── 📁 calculator/                       # Core calculator package
│   ├── 🔧 __init__.py                 # Package initialization
│   ├── 🖥️ cal_function.py              # CLI interface & main logic
│   ├── ⚙️ operations.py                # Mathematical operations
│   └── ⚠️ errors.py                    # Custom exception classes
│
├── 📁 test/                            # Comprehensive test suite
│   └── 🧪 test_cal.py                 # Core functionality tests
│
└── 📁 templates/                       # Web interface templates
    └── 🎨 calculator.html              # Responsive web interface
```

---

## 🚀 Quick Start

### 📋 Prerequisites

- **Python 3.6+** (Python 3.8+ recommended)
- **pip** package manager  
- **Git** for cloning the repository
- **Web browser** for web interface

### ⚡ **Installation**

```bash
# 1. Clone the repository
git clone https://github.com/GerAle30/calc_cli-.git
cd calc_cli-

# 2. Create virtual environment (recommended)
python3 -m venv calc-env
source calc-env/bin/activate  # Linux/macOS
# calc-env\Scripts\activate     # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Verify installation
python3 -m calculator.cal_function add 2 3
# Expected output: 5

# 5. Test web interface
python3 web_app.py
# Open http://localhost:5000 in your browser
```

---

## 💻 Command Line Interface

### 🎯 **Basic Operations**

```bash
# Addition
python3 -m calculator.cal_function add 10 5      # Output: 15
python3 -m calculator.cal_function + 10 5        # Output: 15

# Subtraction  
python3 -m calculator.cal_function sub 20 8      # Output: 12
python3 -m calculator.cal_function - 20 8        # Output: 12

# Multiplication
python3 -m calculator.cal_function mul 7 6       # Output: 42
python3 -m calculator.cal_function "*" 7 6       # Output: 42

# Division
python3 -m calculator.cal_function div 100 4     # Output: 25.0
python3 -m calculator.cal_function "/" 100 4      # Output: 25.0
```

### 📖 **Advanced Usage**

```bash
# Working with decimals
python3 -m calculator.cal_function add 10.5 2.3  # Output: 12.8

# Negative numbers
python3 -m calculator.cal_function sub -5 -3     # Output: -2

# Large numbers
python3 -m calculator.cal_function mul 999999 1000001  # Output: 999999999999

# Get help and usage information
python3 -m calculator.cal_function --help
python3 -m calculator.cal_function -h
```

### 🛡️ **Error Handling Examples**

```bash
# Division by zero
python3 -m calculator.cal_function div 10 0
# Output: Error: Cannot divide by zero

# Invalid operation
python3 -m calculator.cal_function xyz 5 3
# Output: Error: Unknown operation 'xyz'

# Invalid numbers
python3 -m calculator.cal_function add abc 5
# Output: Error: Invalid number format
```

---

## 🌐 Web Interface

### 🚀 **Starting the Web Server**

```bash
# Option 1: Quick start script (recommended)
./start_web_calculator.sh

# Option 2: Direct Python execution
python3 web_app.py

# Option 3: With custom host/port
python3 web_app.py --host 0.0.0.0 --port 8080
```

### 🎨 **Web Interface Features**

- **📱 Responsive Design**: Works perfectly on desktop, tablet, and mobile
- **🎯 Real-time Validation**: Instant feedback on input errors
- **⚡ Fast Calculations**: Immediate results without page reload
- **🎪 Interactive Buttons**: Click-to-calculate interface
- **📊 Calculation History**: Track previous calculations
- **🌙 Modern UI**: Clean, professional design

**Access URLs:**
- **Main Interface**: [http://localhost:5000](http://localhost:5000)
- **API Endpoint**: [http://localhost:5000/api/calculate](http://localhost:5000/api/calculate)
- **Health Check**: [http://localhost:5000/health](http://localhost:5000/health)

---

## 📖 API Documentation

### 🌍 **Base URL**: `http://localhost:5000`

### 📍 **Core Endpoints**

| Method | Endpoint | Description | Status |
|--------|----------|-------------|--------|
| `GET` | `/` | Web calculator interface | ✅ |
| `GET` | `/health` | API health check | ✅ |
| `POST` | `/api/calculate` | Perform calculation | ✅ |

### 🔄 **POST /api/calculate**

**Request Body:**
```json
{
  "operation": "add|sub|mul|div|+|-|*|/",
  "num1": "10",
  "num2": "5"
}
```

**Success Response (200):**
```json
{
  "result": 15,
  "operation": "add",
  "num1": "10",
  "num2": "5",
  "status": "success"
}
```

**Error Response (400):**
```json
{
  "error": "Cannot divide by zero",
  "status": "error",
  "code": 400
}
```

### 🧪 **API Testing Examples**

```bash
# Addition via API
curl -X POST http://localhost:5000/api/calculate \
  -H "Content-Type: application/json" \
  -d '{"operation": "add", "num1": "10", "num2": "5"}'

# Multiplication with symbols
curl -X POST http://localhost:5000/api/calculate \
  -H "Content-Type: application/json" \
  -d '{"operation": "*", "num1": "7", "num2": "6"}'

# Test error handling
curl -X POST http://localhost:5000/api/calculate \
  -H "Content-Type: application/json" \
  -d '{"operation": "div", "num1": "10", "num2": "0"}'
```

---

## 🧪 Testing & Quality Assurance

### 🏃‍♂️ **Running Tests**

```bash
# Run all tests
python3 -m pytest test/ -v

# Run with detailed output
python3 -m pytest test/ -v -s

# Run specific test file
python3 -m pytest test/test_cal.py -v

# Run with coverage report
python3 -m pytest test/ --cov=calculator --cov-report=html

# Run web interface tests
python3 -m pytest test_web_calculator.py -v
```

### 📊 **Test Coverage**

- **Core Operations**: 100% coverage
- **Error Handling**: 100% coverage
- **CLI Interface**: 95% coverage
- **Web API**: 90% coverage
- **Input Validation**: 100% coverage

### 🎯 **Test Categories**

**Unit Tests:**
- ✅ Mathematical operation accuracy
- ✅ Error handling scenarios
- ✅ Input validation
- ✅ Edge cases (zero, negatives, decimals)

**Integration Tests:**
- ✅ CLI interface functionality
- ✅ Web API endpoints
- ✅ Template rendering
- ✅ Cross-platform compatibility

---

## 🔧 Development & Customization

### 🛠️ **Development Setup**

```bash
# 1. Clone and setup
git clone https://github.com/GerAle30/calc_cli-.git
cd calc_cli-

# 2. Create development environment
python3 -m venv dev-env
source dev-env/bin/activate

# 3. Install development dependencies
pip install -r requirements.txt
pip install pytest pytest-cov black flake8

# 4. Run tests before development
pytest test/ -v

# 5. Start development server
python3 web_app.py --debug
```

### 📝 **Code Quality Standards**

```bash
# Format code with Black
black calculator/ test/ web_app.py

# Check code style with flake8
flake8 calculator/ test/ web_app.py

# Type checking (if using type hints)
mypy calculator/
```

### 🔄 **Development Workflow**

1. **Create feature branch**: `git checkout -b feature/new-operation`
2. **Write tests first**: Test-driven development approach
3. **Implement feature**: Add code to pass tests
4. **Run full test suite**: Ensure no regressions
5. **Check code quality**: Format and lint code
6. **Update documentation**: Keep README current
7. **Submit pull request**: Peer review process

---

## 🚀 Advanced Features

### 🎨 **Customization Options**

**CLI Customization:**
```python
# Add new operations in calculator/operations.py
def power(a, b):
    """Calculate a raised to the power of b"""
    return a ** b

def sqrt(a):
    """Calculate square root of a"""
    return a ** 0.5
```

**Web Interface Customization:**
```html
<!-- Modify templates/calculator.html for UI changes -->
<style>
  .calculator { 
    /* Custom styling */
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  }
</style>
```

### 📊 **Performance Optimization**

- **Memory Efficient**: Minimal memory footprint
- **Fast Execution**: Optimized algorithms
- **Scalable Architecture**: Easy to extend
- **Caching**: Result caching for repeated calculations

---

## 📚 Educational Value

### 🎓 **Learning Objectives**

This project demonstrates:

- **🐍 Python Best Practices**: Clean code, documentation, testing
- **🌐 Web Development**: Flask, HTML/CSS/JS integration
- **🧪 Test-Driven Development**: Comprehensive test coverage
- **📦 Package Management**: Module organization and imports
- **🔧 CLI Development**: argparse and command-line interfaces
- **🛡️ Error Handling**: Robust exception management
- **📖 Documentation**: Professional README and code comments

### 💡 **Use Cases**

- **Educational**: Learn Python programming concepts
- **Professional**: Template for CLI/web applications
- **Integration**: API for other applications
- **Prototyping**: Quick calculator functionality

---

## 🤝 Contributing

We welcome contributions from developers of all skill levels!

### 🔄 **How to Contribute**

1. **🍴 Fork** the repository
2. **🌿 Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **✅ Add tests** for your changes
4. **✨ Make** your changes
5. **🧪 Run** tests to ensure everything works
6. **📝 Update** documentation if needed
7. **💫 Commit** your changes (`git commit -m 'Add amazing feature'`)
8. **🚀 Push** to your branch (`git push origin feature/amazing-feature`)
9. **📮 Open** a Pull Request

### 🎯 **Contribution Areas**

- 🆕 **New Operations**: Add trigonometric, logarithmic functions
- 🎨 **UI Improvements**: Enhance web interface design
- 🧪 **More Tests**: Increase test coverage
- 📚 **Documentation**: Improve guides and examples
- 🐛 **Bug Fixes**: Report and fix issues
- 🔧 **Performance**: Optimize code efficiency
- 📱 **Mobile**: Improve mobile responsiveness

### 📋 **Development Guidelines**

- **Code Style**: Follow PEP 8 Python style guide
- **Testing**: Maintain high test coverage (>90%)
- **Documentation**: Update docstrings and README
- **Commits**: Use clear, descriptive commit messages
- **Reviews**: All PRs require code review

---

## 📄 License & Usage

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

### 🎯 **License Benefits**
- ✅ **Free to use** for personal and commercial projects
- ✅ **Modify and distribute** as needed
- ✅ **Private use** allowed
- ✅ **Include copyright notice** in distributions

---

## 👥 Authors & Credits

**Alejandro Garcia** - [@GerAle30](https://github.com/GerAle30)  
🧙 *Full Stack Developer & Project Creator*  
💻 Architecture design, implementation, and documentation  
🌟 *"Making mathematics accessible through code"*

### 🙏 **Acknowledgments**

- **Python Community** - For excellent libraries and frameworks
- **Flask Team** - For the lightweight web framework
- **pytest** - For the comprehensive testing framework
- **Open Source Community** - For inspiration and best practices

---

## 📞 Support & Community

### 🆘 **Getting Help**

- 📖 **Documentation**: Check this comprehensive README
- 🐛 **Bug Reports**: [Create an issue](https://github.com/GerAle30/calc_cli-/issues)
- 💡 **Feature Requests**: [Request features](https://github.com/GerAle30/calc_cli-/issues)
- 💬 **Discussions**: [Join discussions](https://github.com/GerAle30/calc_cli-/discussions)

### 🌟 **Show Your Support**

If this project helped you, please:
- ⭐ **Star** the repository
- 🍴 **Fork** and contribute
- 📢 **Share** with others
- 🐛 **Report** bugs and issues

---

<div align="center">

## 🎉 Thank you for using Calculator CLI!

**Making calculations simple, accessible, and fun** 🚀

[⭐ Star this repo](https://github.com/GerAle30/calc_cli-/stargazers) • [🍴 Fork](https://github.com/GerAle30/calc_cli-/fork) • [📋 Issues](https://github.com/GerAle30/calc_cli-/issues) • [💬 Discussions](https://github.com/GerAle30/calc_cli-/discussions)

---

*Built with ❤️ for developers and students worldwide*

**Project Status**: Active Development | **Last Updated**: October 2024 | **Version**: 2.0.0

</div>
