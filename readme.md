# Advanced Calculator Application

A feature-rich command-line calculator application built with Python, implementing professional software design patterns including Strategy Pattern, Observer Pattern, and comprehensive error handling.

## ✨ Features

### Core Functionality
- **Arithmetic Operations**: Addition, Subtraction, Multiplication, Division
- **Advanced Operations**: Power and Root calculations
- **Interactive REPL**: User-friendly command-line interface
- **Calculation History**: Persistent storage with undo/redo capabilities
- **Auto-save**: Automatic history saving after each operation
- **Error Handling**: Comprehensive validation and error management

### Technical Features
- **Design Patterns**: Strategy and Observer patterns implementation
- **Data Persistence**: CSV-based history storage
- **Logging**: Detailed operation logging with configurable levels
- **Type Safety**: Decimal precision for accurate calculations
- **Configuration Management**: Centralized settings via environment variables
- **Test Coverage**: Comprehensive test suite with pytest
- **Input Validation**: Robust validation for all user inputs

## 🏗️ Design Patterns

### Strategy Pattern
Implements different calculation strategies for various operations:
```python
# Each operation is a separate strategy
addition = OperationFactory.create_operation('add')
calculator.set_operation(addition)
result = calculator.perform_operation(5, 3)
```

### Observer Pattern
Notifies observers (logging, auto-save) on calculation events:
```python
calculator.add_observer(LoggingObserver())
calculator.add_observer(AutoSaveObserver(calculator))
```

## 📁 Project Structure

```
assignment-5/
├── app/
│   ├── __init__.py
│   ├── calculation.py          # Calculation data model
│   ├── calculator.py            # Main calculator class
│   ├── calculator_config.py     # Configuration management
│   ├── calculator_memento.py    # Memento pattern for state
│   ├── calculator_repl.py       # REPL interface
│   ├── exceptions.py            # Custom exception classes
│   ├── history.py               # History and observer implementations
│   ├── input_validators.py      # Input validation utilities
│   └── operations.py            # Operation strategies
├── tests/
│   ├── __init__.py
│   ├── conftest.py              # Pytest configuration
│   ├── test_calculation.py
│   ├── test_calculator.py
│   ├── test_calculator_repl.py
│   ├── test_config.py
│   ├── test_exceptions.py
│   ├── test_history.py
│   ├── test_memento.py
│   ├── test_operations.py
│   └── test_validators.py
├── .env.example                 # Environment variables template
├── .gitignore
├── pytest.ini                   # Pytest configuration
├── requirements.txt             # Python dependencies
└── README.md
```

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Git

### Installation Steps

1. **Clone the Repository**
   ```bash
   git clone https://github.com/techy-Nik/assignment-5.git
   cd assignment-5
   ```

2. **Create Virtual Environment**
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate

   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables**
   ```bash
   # Copy the example environment file
   cp .env.example .env
   
   # Edit .env file with your preferred settings (optional)
   # Default values work out of the box
   ```

5. **Verify Installation**
   ```bash
   # Run tests to ensure everything is working
   pytest tests/ -v
   ```

## 💻 Usage

### Starting the Calculator

Run the REPL interface:
```bash
python -m main.py
```

### Available Commands

#### Arithmetic Operations
```
add          - Add two numbers
subtract     - Subtract second number from first
multiply     - Multiply two numbers
divide       - Divide first number by second
power        - Raise first number to second power
root         - Calculate nth root of first number
```

#### History Management
```
history      - Show calculation history
clear        - Clear calculation history
undo         - Undo the last calculation
redo         - Redo the last undone calculation
```

#### File Operations
```
save         - Save calculation history to file
load         - Load calculation history from file
```

#### Other Commands
```
help         - Show help message
exit         - Exit the calculator
```

### Usage Example

```
==========================================
  Calculator REPL
==========================================
Type 'help' for available commands.

➤ Enter command: add

📝 Enter numbers (or 'cancel' to abort):
  First number: 15
  Second number: 27

✨ Result: 42

➤ Enter command: history

==========================================
  CALCULATION HISTORY
==========================================
  1. Addition: 15 + 27 = 42
==========================================

➤ Enter command: exit

🔄 Saving history...
✅ History saved successfully.

👋 Goodbye!
```

## 🧪 Testing

### Run All Tests
```bash
pytest tests/ -v
```

### Run Specific Test File
```bash
pytest tests/test_calculator.py -v
```

### Run with Coverage Report
```bash
pytest tests/ --cov=app --cov-report=html
```

### View Coverage Report
```bash
# Open htmlcov/index.html in your browser
# On Windows
start htmlcov/index.html

# On macOS
open htmlcov/index.html

# On Linux
xdg-open htmlcov/index.html
```

### Test Structure
- **Unit Tests**: Individual component testing
- **Integration Tests**: Multi-component interaction testing
- **Fixtures**: Reusable test configurations in `conftest.py`
- **Mocking**: External dependencies mocked for isolation

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Application Configuration
CALCULATOR_AUTO_SAVE=true

# History Settings
MAX_HISTORY_SIZE=100

# Encoding (relative to project root)
CALCULATOR_DEFAULT_ENCODING=utf-8
```



#### Calculator
Main calculator class implementing:
- Operation execution with Strategy pattern
- History management
- Observer notifications
- Undo/redo functionality

#### CalculatorREPL
Interactive command-line interface providing:
- User-friendly command processing
- Input validation
- Error handling and display
- Formatted output

#### OperationFactory
Factory for creating operation strategies:
- Addition, Subtraction, Multiplication, Division
- Power and Root calculations
- Extensible for new operations

### Error Handling

Custom exceptions for better error management:
- `ValidationError`: Invalid input or parameters
- `OperationError`: Operation execution failures
- Detailed error messages for user guidance


## 👨‍💻 Author

**Nikunj Kantaria** - [techy-Nik](https://github.com/techy-Nik)
**Date : 06/10/2025**


