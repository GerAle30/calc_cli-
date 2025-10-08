#!/usr/bin/env python3
"""
Web interface for the Calculator CLI
Run this to access your calculator through a web browser on localhost
"""

from flask import Flask, render_template, request, redirect, url_for
from calculator.operations import add, sub, mul, div
from calculator.errors import CalcError

app = Flask(__name__)

# Operations mapping
OPERATIONS = {
    'add': add,
    'sub': sub, 
    'mul': mul,
    'div': div,
    '+': add,
    '-': sub,
    '*': mul,
    '/': div,
}

# Operation symbols for display
OPERATION_SYMBOLS = {
    'add': '+',
    'sub': '−',
    'mul': '×', 
    'div': '÷',
    '+': '+',
    '-': '−',
    '*': '×',
    '/': '÷',
}

@app.route('/', methods=['GET', 'POST'])
def calculator():
    if request.method == 'POST':
        try:
            # Get form data
            operation = request.form.get('operation')
            num1 = request.form.get('num1')
            num2 = request.form.get('num2')
            
            # Validate operation
            if operation not in OPERATIONS:
                return render_template('calculator.html', 
                                     error="Invalid operation selected",
                                     operation=operation, 
                                     num1=num1, 
                                     num2=num2)
            
            # Perform calculation
            op_function = OPERATIONS[operation]
            result = op_function(num1, num2)
            
            # Format result (show integer if it's a whole number)
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            
            return render_template('calculator.html',
                                 result=result,
                                 operation=operation,
                                 operation_symbol=OPERATION_SYMBOLS[operation],
                                 num1=num1,
                                 num2=num2)
                                 
        except CalcError as e:
            return render_template('calculator.html',
                                 error=str(e),
                                 operation=operation,
                                 num1=num1,
                                 num2=num2)
        except Exception as e:
            return render_template('calculator.html',
                                 error=f"Unexpected error: {e}",
                                 operation=operation,
                                 num1=num1,
                                 num2=num2)
    
    # GET request - show empty form
    return render_template('calculator.html')

@app.route('/api/calculate', methods=['POST'])
def api_calculate():
    """
    API endpoint for programmatic access
    Usage: POST /api/calculate with JSON: {"operation": "add", "num1": "5", "num2": "3"}
    """
    try:
        data = request.get_json()
        operation = data.get('operation')
        num1 = data.get('num1')
        num2 = data.get('num2')
        
        if operation not in OPERATIONS:
            return {"error": "Invalid operation"}, 400
        
        op_function = OPERATIONS[operation]
        result = op_function(num1, num2)
        
        # Format result
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        
        return {
            "result": result,
            "operation": operation,
            "num1": num1,
            "num2": num2
        }
        
    except CalcError as e:
        return {"error": str(e)}, 400
    except Exception as e:
        return {"error": f"Unexpected error: {e}"}, 500

if __name__ == '__main__':
    print("🧮 Calculator CLI Web Interface")
    print("=" * 40)
    print("🌐 Starting web server...")
    print("📍 Open your browser and go to: http://localhost:5000")
    print("🔄 Press Ctrl+C to stop the server")
    print("=" * 40)
    
    app.run(debug=True, host='0.0.0.0', port=5000)