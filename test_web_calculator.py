#!/usr/bin/env python3
"""
Test script for the web calculator
This will verify all components work before starting the web server
"""

import sys
import time
import requests
import threading
from web_app import app

def test_calculator_operations():
    """Test the core calculator operations"""
    print("🧮 Testing Calculator Operations...")
    
    from calculator.operations import add, sub, mul, div
    from calculator.errors import DivisionByZeroError, InvalidOperandError
    
    # Test basic operations
    tests = [
        (add, 5, 3, 8, "Addition"),
        (sub, 10, 4, 6, "Subtraction"), 
        (mul, 7, 6, 42, "Multiplication"),
        (div, 15, 3, 5, "Division"),
    ]
    
    for func, a, b, expected, name in tests:
        result = func(a, b)
        if result == expected:
            print(f"   ✅ {name}: {a} {'+' if func == add else '-' if func == sub else '*' if func == mul else '/'} {b} = {result}")
        else:
            print(f"   ❌ {name}: Expected {expected}, got {result}")
            return False
    
    # Test error handling
    try:
        div(1, 0)
        print("   ❌ Division by zero should raise an error")
        return False
    except DivisionByZeroError:
        print("   ✅ Division by zero error handling works")
    
    try:
        add("invalid", 5)
        print("   ❌ Invalid operand should raise an error")
        return False
    except InvalidOperandError:
        print("   ✅ Invalid operand error handling works")
    
    return True

def test_web_server():
    """Test the web server functionality"""
    print("\n🌐 Testing Web Server...")
    
    # Start Flask server in a separate thread
    def run_server():
        app.run(host='0.0.0.0', port=5001, debug=False, use_reloader=False)
    
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()
    
    # Wait for server to start
    time.sleep(2)
    
    try:
        # Test homepage
        print("   🔄 Testing homepage...")
        response = requests.get("http://localhost:5001", timeout=5)
        if response.status_code == 200 and "Calculator CLI" in response.text:
            print("   ✅ Homepage loads successfully")
        else:
            print(f"   ❌ Homepage failed: Status {response.status_code}")
            return False
        
        # Test API endpoint
        print("   🔄 Testing API endpoint...")
        api_data = {"operation": "add", "num1": "10", "num2": "5"}
        api_response = requests.post("http://localhost:5001/api/calculate", 
                                   json=api_data, timeout=5)
        
        if api_response.status_code == 200:
            result = api_response.json()
            if result.get("result") == 15:
                print("   ✅ API endpoint works correctly")
            else:
                print(f"   ❌ API returned wrong result: {result}")
                return False
        else:
            print(f"   ❌ API failed: Status {api_response.status_code}")
            return False
        
        # Test form submission
        print("   🔄 Testing form submission...")
        form_data = {"operation": "mul", "num1": "6", "num2": "7"}
        form_response = requests.post("http://localhost:5001", data=form_data, timeout=5)
        
        if form_response.status_code == 200 and "42" in form_response.text:
            print("   ✅ Form submission works correctly")
        else:
            print("   ❌ Form submission failed")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"   ❌ Web server test failed: {e}")
        return False
    
    return True

def main():
    print("🔧 Calculator Web App - Comprehensive Test")
    print("=" * 50)
    
    # Test 1: Core calculator operations
    if not test_calculator_operations():
        print("\n❌ Calculator operations test failed!")
        sys.exit(1)
    
    # Test 2: Web server functionality 
    if not test_web_server():
        print("\n❌ Web server test failed!")
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print("🎉 ALL TESTS PASSED! Your web calculator is ready!")
    print("=" * 50)
    print()
    print("🚀 To start the web calculator:")
    print("   python3 web_app.py")
    print()
    print("🌐 Then open your browser and go to:")
    print("   http://localhost:5000")
    print()
    print("📱 Or use the network IP to access from other devices:")
    print("   http://10.151.26.48:5000")  # Using the IP we saw earlier
    print()

if __name__ == "__main__":
    main()