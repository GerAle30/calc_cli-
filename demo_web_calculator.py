#!/usr/bin/env python3
"""
Demo script to show the web calculator working
This simulates what happens when you use the web interface
"""

import requests
import json
import time
import threading
from web_app import app

def run_demo_server():
    """Start the demo server"""
    app.run(host='0.0.0.0', port=5002, debug=False, use_reloader=False)

def demo_web_calculator():
    """Demonstrate the web calculator functionality"""
    print("🧮 Calculator Web Interface Demo")
    print("=" * 40)
    
    # Start server in background
    server_thread = threading.Thread(target=run_demo_server, daemon=True)
    server_thread.start()
    time.sleep(2)
    
    # Demo calculations via API
    calculations = [
        {"operation": "add", "num1": "15", "num2": "25", "desc": "Addition"},
        {"operation": "sub", "num1": "100", "num2": "30", "desc": "Subtraction"},
        {"operation": "mul", "num1": "8", "num2": "9", "desc": "Multiplication"},
        {"operation": "div", "num1": "84", "num2": "7", "desc": "Division"},
    ]
    
    print("\n🔥 Testing Web Calculator API:")
    print("-" * 30)
    
    for calc in calculations:
        try:
            response = requests.post("http://localhost:5002/api/calculate", 
                                   json=calc, timeout=5)
            if response.status_code == 200:
                result = response.json()
                op_symbols = {"add": "+", "sub": "-", "mul": "×", "div": "÷"}
                symbol = op_symbols.get(calc["operation"], calc["operation"])
                print(f"✅ {calc['desc']}: {calc['num1']} {symbol} {calc['num2']} = {result['result']}")
            else:
                print(f"❌ {calc['desc']}: API error {response.status_code}")
        except Exception as e:
            print(f"❌ {calc['desc']}: {e}")
    
    # Test error handling
    print("\n🛡️ Testing Error Handling:")
    print("-" * 25)
    
    error_tests = [
        {"operation": "div", "num1": "10", "num2": "0", "desc": "Division by zero"},
        {"operation": "add", "num1": "hello", "num2": "5", "desc": "Invalid input"},
    ]
    
    for test in error_tests:
        try:
            response = requests.post("http://localhost:5002/api/calculate", 
                                   json=test, timeout=5)
            if response.status_code == 400:  # Expected error
                error = response.json()
                print(f"✅ {test['desc']}: {error.get('error', 'Error handled correctly')}")
            else:
                print(f"❌ {test['desc']}: Expected error but got {response.status_code}")
        except Exception as e:
            print(f"❌ {test['desc']}: {e}")
    
    print("\n" + "=" * 40)
    print("🌐 WEB INTERFACE DEMO COMPLETE!")
    print("=" * 40)
    print()
    print("🚀 Your web calculator is ready to use!")
    print("📍 Start it with: python3 web_app.py")
    print("🌐 Then visit: http://localhost:5000")
    print()
    print("💡 Features available:")
    print("   • Beautiful web interface")
    print("   • Real-time calculations")
    print("   • Error handling")
    print("   • API endpoint for automation")
    print("   • Mobile-responsive design")

if __name__ == "__main__":
    demo_web_calculator()