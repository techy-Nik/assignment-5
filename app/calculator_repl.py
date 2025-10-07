########################
# Calculator REPL       #
########################

from decimal import Decimal
import logging

from app.calculator import Calculator
from app.exceptions import OperationError, ValidationError
from app.history import AutoSaveObserver, LoggingObserver
from app.operations import OperationFactory


class CalculatorREPL:
    """Enhanced REPL interface for the calculator with improved organization."""
    
    OPERATION_COMMANDS = ['add', 'subtract', 'multiply', 'divide', 'power', 'root']
    
    def __init__(self):
        """Initialize the calculator and register observers."""
        self.calc = Calculator()
        self.calc.add_observer(LoggingObserver())
        self.calc.add_observer(AutoSaveObserver(self.calc))
        self.running = True
    
    def display_welcome(self):
        """Display welcome message."""
        print("=" * 50)
        print("  Calculator REPL")
        print("=" * 50)
        print("Type 'help' for available commands.\n")
    
    def display_help(self):
        """Display help information with organized sections."""
        print("\n" + "=" * 50)
        print("  AVAILABLE COMMANDS")
        print("=" * 50)
        print("\n📊 Operations:")
        print("  add          - Add two numbers")
        print("  subtract     - Subtract second number from first")
        print("  multiply     - Multiply two numbers")
        print("  divide       - Divide first number by second")
        print("  power        - Raise first number to second power")
        print("  root         - Calculate nth root of first number")
        print("\n📜 History Management:")
        print("  history      - Show calculation history")
        print("  clear        - Clear calculation history")
        print("  undo         - Undo the last calculation")
        print("  redo         - Redo the last undone calculation")
        print("\n💾 File Operations:")
        print("  save         - Save calculation history to file")
        print("  load         - Load calculation history from file")
        print("\n🚪 Other:")
        print("  help         - Show this help message")
        print("  exit         - Exit the calculator")
        print("=" * 50 + "\n")
    
    def display_history(self):
        """Display calculation history in a formatted manner."""
        history = self.calc.show_history()
        if not history:
            print("\n📭 No calculations in history\n")
        else:
            print("\n" + "=" * 50)
            print("  CALCULATION HISTORY")
            print("=" * 50)
            for i, entry in enumerate(history, 1):
                print(f"  {i}. {entry}")
            print("=" * 50 + "\n")
    
    def handle_exit(self):
        """Handle exit command with history saving."""
        print("\n🔄 Saving history...")
        try:
            self.calc.save_history()
            print("✅ History saved successfully.")
        except Exception as e:
            print(f"⚠️  Warning: Could not save history: {e}")
        print("\n👋 Goodbye!\n")
        self.running = False
    
    def handle_history_command(self, command):
        """Handle history-related commands."""
        if command == 'history':
            self.display_history()
            return True
        
        if command == 'clear':
            self.calc.clear_history()
            print("✅ History cleared\n")
            return True
        
        if command == 'undo':
            if self.calc.undo():
                print("↩️  Operation undone\n")
            else:
                print("⚠️  Nothing to undo\n")
            return True
        
        if command == 'redo':
            if self.calc.redo():
                print("↪️  Operation redone\n")
            else:
                print("⚠️  Nothing to redo\n")
            return True
        
        return False
    
    def handle_file_command(self, command):
        """Handle file operations (save/load)."""
        if command == 'save':
            try:
                self.calc.save_history()
                print("✅ History saved successfully\n")
            except Exception as e:
                print(f"❌ Error saving history: {e}\n")
            return True
        
        if command == 'load':
            try:
                self.calc.load_history()
                print("✅ History loaded successfully\n")
            except Exception as e:
                print(f"❌ Error loading history: {e}\n")
            return True
        
        return False
    
    def get_operation_inputs(self):
        """Get and validate operation inputs from user."""
        print("\n📝 Enter numbers (or 'cancel' to abort):")
        
        a = input("  First number: ").strip()
        if a.lower() == 'cancel':
            print("🚫 Operation cancelled\n")
            return None, None
        
        b = input("  Second number: ").strip()
        if b.lower() == 'cancel':
            print("🚫 Operation cancelled\n")
            return None, None
        
        return a, b
    
    def handle_operation(self, command):
        """Handle arithmetic operations."""
        if command not in self.OPERATION_COMMANDS:
            return False
        
        try:
            a, b = self.get_operation_inputs()
            if a is None or b is None:
                return True
            
            # Create operation and perform calculation
            operation = OperationFactory.create_operation(command)
            self.calc.set_operation(operation)
            result = self.calc.perform_operation(a, b)
            
            # Normalize Decimal results
            if isinstance(result, Decimal):
                result = result.normalize()
            
            print(f"\n✨ Result: {result}\n")
            
        except (ValidationError, OperationError) as e:
            print(f"\n❌ Error: {e}\n")
        except Exception as e:
            print(f"\n⚠️  Unexpected error: {e}\n")
        
        return True
    
    def process_command(self, command):
        """Process a single command."""
        command = command.lower().strip()
        
        if not command:
            return
        
        if command == 'help':
            self.display_help()
            return
        
        if command == 'exit':
            self.handle_exit()
            return
        
        # Try each command handler
        if self.handle_history_command(command):
            return
        
        if self.handle_file_command(command):
            return
        
        if self.handle_operation(command):
            return
        
        # Unknown command
        print(f"\n❓ Unknown command: '{command}'")
        print("   Type 'help' for available commands.\n")
    
    def run(self):
        """Main REPL loop."""
        self.display_welcome()
        
        while self.running:
            try:
                command = input("➤ Enter command: ")
                self.process_command(command)
                
            except KeyboardInterrupt:
                print("\n\n🚫 Operation cancelled\n")
                continue
            
            except EOFError:
                print("\n\n🔚 Input terminated. Exiting...\n")
                self.handle_exit()
                break
            
            except Exception as e:
                print(f"\n⚠️  Error: {e}\n")
                continue


def calculator_repl():
    """
    Command-line interface for the calculator.

    Implements a Read-Eval-Print Loop (REPL) that continuously prompts the user
    for commands, processes arithmetic operations, and manages calculation history.
    
    This is the main entry point that maintains backward compatibility.
    """
    try:
        repl = CalculatorREPL()
        repl.run()
    except Exception as e:
        print(f"\n💥 Fatal error: {e}\n")
        logging.error(f"Fatal error in calculator REPL: {e}")
        raise